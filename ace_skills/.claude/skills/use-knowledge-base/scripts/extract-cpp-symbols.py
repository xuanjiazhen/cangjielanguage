#!/usr/bin/env python3
"""Extract C++ symbols (classes, methods, free functions) from Cangjie compiler source.

Regex-based extractor tailored to the Cangjie compiler coding style:
- Doxygen comments (/** ... */ and /// ...)
- namespace Cangjie::XXX { ... }
- class/struct with public/private/protected sections
- Free functions with return types
- #include dependencies

Outputs structured JSON per-file to stdout or a directory.

Usage:
    python3 extract-cpp-symbols.py --source-dir /path/to/cangjie_compiler --output-dir ./extracted
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Optional


# Module mapping: directory name -> module id
MODULE_MAP = {
    "AST": "ast",
    "Basic": "basic",
    "CHIR": "chir",
    "CodeGen": "codegen",
    "ConditionalCompilation": "conditional-compilation",
    "Driver": "driver",
    "Frontend": "frontend",
    "FrontendTool": "frontend-tool",
    "IncrementalCompilation": "incremental-compilation",
    "Lex": "lex",
    "Macro": "macro",
    "Mangle": "mangle",
    "MetaTransformation": "meta-transformation",
    "Modules": "modules",
    "Option": "option",
    "Parse": "parse",
    "Sema": "sema",
    "Utils": "utils",
}


def detect_module(filepath: str) -> str:
    """Detect module id from file path."""
    parts = Path(filepath).parts
    for p in parts:
        if p in MODULE_MAP:
            return MODULE_MAP[p]
    return "unknown"


def strip_comments_and_strings(text: str) -> str:
    """Remove string literals and inline comments to avoid false matches.
    Keeps block structure intact (same line count)."""
    # Remove string literals
    result = re.sub(r'"(?:[^"\\]|\\.)*"', '""', text)
    # Remove single-line // comments (but NOT /// doxygen)
    result = re.sub(r'(?<!/)//(?!/)[^\n]*', '', result)
    return result


def extract_doxygen_before(lines: list[str], line_idx: int) -> str:
    """Extract Doxygen comment block immediately before line_idx."""
    comments = []
    i = line_idx - 1
    # Collect /// style
    while i >= 0 and lines[i].strip().startswith("///"):
        comments.insert(0, lines[i].strip().lstrip("/").strip())
        i -= 1
    if comments:
        return " ".join(comments)

    # Collect /** ... */ style
    if i >= 0 and lines[i].strip().endswith("*/"):
        block = []
        while i >= 0:
            line = lines[i].strip()
            block.insert(0, line)
            if line.startswith("/**") or line.startswith("/*"):
                break
            i -= 1
        # Parse the block
        text = " ".join(block)
        text = re.sub(r'/\*\*?', '', text)
        text = re.sub(r'\*/', '', text)
        text = re.sub(r'\s*\*\s*', ' ', text)
        # Extract @brief if present
        m = re.search(r'@brief\s+(.+?)(?:@param|@return|$)', text, re.DOTALL)
        if m:
            return m.group(1).strip().rstrip('.')
        # Remove @param, @return etc
        text = re.sub(r'@\w+\s+[^\n@]*', '', text)
        return text.strip()

    return ""


def extract_file_description(lines: list[str]) -> str:
    """Extract @file description from top of file."""
    for i, line in enumerate(lines[:30]):
        if "@file" in line:
            # Look for description in next lines
            desc_lines = []
            for j in range(i + 1, min(i + 5, len(lines))):
                l = lines[j].strip().lstrip("*").strip()
                if not l or l.startswith("@") or l.startswith("#"):
                    break
                desc_lines.append(l)
            return " ".join(desc_lines)
    return ""


def extract_includes(text: str) -> list[str]:
    """Extract #include directives."""
    return re.findall(r'#include\s+"([^"]+)"', text)


def find_class_declarations(text: str, lines: list[str]) -> list[dict]:
    """Find class/struct declarations with their methods."""
    classes = []
    # Match class/struct Name [: bases] {
    pattern = re.compile(
        r'^(\s*)(class|struct)\s+(\w+)\s*'
        r'(?:final\s*)?'
        r'(?::\s*(.+?))?\s*\{',
        re.MULTILINE
    )

    for m in pattern.finditer(text):
        class_type = m.group(2)
        class_name = m.group(3)
        bases_str = m.group(4) or ""
        start_pos = m.start()
        brace_start = m.end() - 1

        # Skip forward declarations (no body)
        if class_name in ("__attribute__",):
            continue

        # Get line number
        line_num = text[:start_pos].count('\n') + 1

        # Extract Doxygen comment
        description = extract_doxygen_before(lines, line_num - 1)

        # Parse base classes
        base_classes = []
        if bases_str:
            for b in bases_str.split(","):
                b = b.strip()
                b = re.sub(r'^(public|protected|private)\s+', '', b)
                b = b.strip()
                if b:
                    base_classes.append(b)

        # Find matching closing brace
        depth = 1
        pos = brace_start + 1
        while pos < len(text) and depth > 0:
            if text[pos] == '{':
                depth += 1
            elif text[pos] == '}':
                depth -= 1
            pos += 1
        class_body = text[brace_start + 1:pos - 1]

        # Extract methods
        methods = extract_methods(class_body, lines, text[:brace_start + 1].count('\n'))

        # Extract nested types
        nested = re.findall(r'(?:class|struct|enum)\s+(\w+)\s*[{;:]', class_body)
        nested = [n for n in nested if n != class_name]

        classes.append({
            "name": class_name,
            "type": class_type,
            "line": line_num,
            "description": description,
            "baseClasses": base_classes,
            "nestedTypes": nested[:10],  # limit
            "methods": methods,
        })

    return classes


def extract_call_targets(text: str, func_start: int, func_name: str) -> list[str]:
    """Extract function/method calls from a function body.

    Finds the function body starting at func_start (position of opening '{'),
    then extracts all function-call-like patterns from it.
    """
    # Find matching closing brace
    depth = 1
    pos = func_start + 1
    while pos < len(text) and depth > 0:
        if text[pos] == '{':
            depth += 1
        elif text[pos] == '}':
            depth -= 1
        pos += 1
    body = text[func_start + 1:pos - 1]

    # Extract call targets: word followed by (
    # Handles: FuncName(, obj.Method(, Class::StaticMethod(, ptr->Method(
    calls = set()
    for m in re.finditer(r'(?:(?:\w+(?:->|\.))|(?:\w+::))*(\w+)\s*\(', body):
        callee = m.group(1)
        # Skip keywords and common false positives
        if callee in ("if", "for", "while", "switch", "return", "sizeof", "typeof",
                       "static_cast", "dynamic_cast", "reinterpret_cast", "const_cast",
                       "static_assert", "assert", "decltype", "throw", "catch",
                       "new", "delete", func_name):
            continue
        # Skip all-uppercase macros (LOG_DEBUG, CJC_ASSERT, etc.)
        if callee.isupper() and len(callee) > 2:
            continue
        calls.add(callee)
    return sorted(calls)


def extract_methods(class_body: str, file_lines: list[str], body_start_line: int) -> list[dict]:
    """Extract method declarations from a class body."""
    methods = []
    current_visibility = "private"  # default for class

    body_lines = class_body.split('\n')

    for i, line in enumerate(body_lines):
        stripped = line.strip()

        # Track visibility
        if stripped.startswith("public:"):
            current_visibility = "public"
            continue
        elif stripped.startswith("protected:"):
            current_visibility = "protected"
            continue
        elif stripped.startswith("private:"):
            current_visibility = "private"
            continue

        # Skip empty, comments, preprocessor, using, typedef, friend, enum, static const
        if (not stripped or stripped.startswith("//") or stripped.startswith("/*")
                or stripped.startswith("*") or stripped.startswith("#")
                or stripped.startswith("using ") or stripped.startswith("typedef ")
                or stripped.startswith("friend ") or stripped.startswith("enum ")
                or stripped.startswith("static const") or stripped.startswith("static constexpr")):
            continue

        # Match method declarations
        # Pattern: [static] [virtual] [const] ReturnType MethodName(params) [const] [override] [= 0|default|delete] ;
        # Also match constructors/destructors
        method_match = re.match(
            r'((?:static\s+|virtual\s+|explicit\s+|inline\s+|constexpr\s+)*)'  # qualifiers
            r'([\w:*&<>\s,]+?)\s+'  # return type (greedy but stops at name)
            r'(\w+)\s*'  # method name
            r'\(([^)]*)\)'  # params
            r'([^;{]*)'  # trailing qualifiers
            r'[;{]',  # end
            stripped
        )

        # Constructor/destructor pattern
        if not method_match:
            method_match = re.match(
                r'((?:explicit\s+|inline\s+)*)'
                r'(~?\w+)\s*'  # ctor/dtor name
                r'\(([^)]*)\)'
                r'([^;{]*)'
                r'[;{]',
                stripped
            )
            if method_match:
                qualifiers = method_match.group(1).strip()
                name = method_match.group(2).strip()

                # Skip control flow keywords
                if name.lstrip("~") in ("if", "for", "while", "switch", "return", "delete",
                                         "new", "class", "struct", "do", "else", "try",
                                         "catch", "throw", "auto", "sizeof", "typeof",
                                         "static_assert", "assert", "case"):
                    continue

                params = method_match.group(3).strip()
                trailing = method_match.group(4).strip()
                is_static = "static" in qualifiers
                is_virtual = "virtual" in qualifiers

                # Get description from file_lines
                file_line_idx = body_start_line + i
                desc = ""
                if file_line_idx < len(file_lines):
                    desc = extract_doxygen_before(file_lines, file_line_idx)

                sig = f"{qualifiers + ' ' if qualifiers else ''}{name}({params})"
                if trailing:
                    sig += f" {trailing}"

                methods.append({
                    "name": name,
                    "signature": sig.strip(),
                    "description": desc,
                    "visibility": current_visibility,
                    "line": body_start_line + i + 1,
                    "isStatic": is_static,
                    "isVirtual": is_virtual,
                })
                continue

        if method_match and len(method_match.groups()) >= 5:
            qualifiers = method_match.group(1).strip()
            ret_type = method_match.group(2).strip()
            name = method_match.group(3).strip()
            params = method_match.group(4).strip()
            trailing = method_match.group(5).strip()

            # Skip if name looks like a type or keyword
            if name in ("if", "for", "while", "switch", "return", "delete", "new",
                        "class", "struct", "do", "else", "try", "catch", "throw",
                        "auto", "sizeof", "typeof", "static_assert", "assert", "case",
                        "break", "continue", "goto", "namespace", "template"):
                continue

            is_static = "static" in qualifiers
            is_virtual = "virtual" in qualifiers

            file_line_idx = body_start_line + i
            desc = ""
            if file_line_idx < len(file_lines):
                desc = extract_doxygen_before(file_lines, file_line_idx)

            sig = f"{qualifiers + ' ' if qualifiers else ''}{ret_type} {name}({params})"
            if trailing:
                sig += f" {trailing}"

            methods.append({
                "name": name,
                "signature": sig.strip(),
                "description": desc,
                "visibility": current_visibility,
                "line": body_start_line + i + 1,
                "isStatic": is_static,
                "isVirtual": is_virtual,
            })

    return methods


def extract_free_functions(text: str, lines: list[str], classes: list[dict]) -> list[dict]:
    """Extract free (non-member) functions from file."""
    functions = []
    class_names = {c["name"] for c in classes}

    # Find function definitions: ReturnType FuncName(params) {
    # Must be at top level (not inside class body)
    # We use a simplified approach: find lines that look like function defs
    # outside of class bodies

    # First, find all class body ranges to exclude
    exclude_ranges = []
    for c in classes:
        # Find the class in text and its body range
        pattern = re.compile(
            rf'(?:class|struct)\s+{re.escape(c["name"])}\s*(?:final\s*)?(?::[^{{]*?)?\s*\{{',
            re.MULTILINE
        )
        m = pattern.search(text)
        if m:
            brace_start = m.end() - 1
            depth = 1
            pos = brace_start + 1
            while pos < len(text) and depth > 0:
                if text[pos] == '{':
                    depth += 1
                elif text[pos] == '}':
                    depth -= 1
                pos += 1
            exclude_ranges.append((brace_start, pos))

    def in_class_body(pos: int) -> bool:
        for start, end in exclude_ranges:
            if start <= pos <= end:
                return True
        return False

    # Match function definitions
    func_pattern = re.compile(
        r'^([\w:*&<>\s]+?)\s+'  # return type
        r'(\w[\w:]*)\s*'  # function name (may include Class::)
        r'\(([^)]*)\)\s*'  # params
        r'(?:const\s*)?'
        r'\{',  # opening brace
        re.MULTILINE
    )

    for m in func_pattern.finditer(text):
        if in_class_body(m.start()):
            continue

        ret_type = m.group(1).strip()
        name = m.group(2).strip()
        params = m.group(3).strip()

        # Skip keywords and common false positives
        if name in ("if", "for", "while", "switch", "return", "main", "namespace",
                     "class", "struct", "enum", "template", "using", "typedef"):
            continue
        if ret_type in ("namespace", "class", "struct", "enum", "template", "using", "typedef", "return"):
            continue

        line_num = text[:m.start()].count('\n') + 1
        desc = extract_doxygen_before(lines, line_num - 1)

        sig = f"{ret_type} {name}({params})"

        # Extract call targets from function body
        brace_pos = m.end() - 1
        calls = extract_call_targets(text, brace_pos, name.split("::")[-1])

        # Class::Method implementations → store as method_impls for later merging
        if "::" in name:
            parts = name.rsplit("::", 1)
            functions.append({
                "name": name,
                "className": parts[0],
                "methodName": parts[1],
                "signature": sig,
                "description": desc,
                "line": line_num,
                "calls": calls,
                "_isMethodImpl": True,
            })
            continue

        functions.append({
            "name": name,
            "signature": sig,
            "description": desc,
            "line": line_num,
            "calls": calls,
        })

    return functions


def extract_namespaces(text: str) -> list[str]:
    """Extract namespace declarations."""
    namespaces = re.findall(r'namespace\s+([\w:]+)\s*\{', text)
    # Also match 'using namespace'
    using_ns = re.findall(r'using\s+namespace\s+([\w:]+)\s*;', text)
    return list(set(namespaces + using_ns))


def process_file(filepath: Path, source_root: Path) -> dict:
    """Process a single C++ file and extract symbols."""
    try:
        content = filepath.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return None

    lines = content.split('\n')
    rel_path = str(filepath.relative_to(source_root))
    module_id = detect_module(rel_path)

    file_desc = extract_file_description(lines)
    includes = extract_includes(content)
    namespaces = extract_namespaces(content)
    classes = find_class_declarations(content, lines)
    all_extracted = extract_free_functions(content, lines, classes)

    # Separate method implementations from true free functions
    free_functions = []
    method_impls = []
    for fn in all_extracted:
        if fn.get("_isMethodImpl"):
            del fn["_isMethodImpl"]
            method_impls.append(fn)
        else:
            free_functions.append(fn)

    # Merge method_impl call chains into class methods
    class_by_name = {c["name"]: c for c in classes}
    for impl in method_impls:
        cls_name = impl["className"]
        method_name = impl["methodName"]
        if cls_name in class_by_name:
            cls = class_by_name[cls_name]
            for m in cls["methods"]:
                if m["name"] == method_name:
                    m["calls"] = impl.get("calls", [])
                    if not m.get("description") and impl.get("description"):
                        m["description"] = impl["description"]
                    break
            else:
                # Method not found in header decl — add it (defined only in .cpp)
                cls["methods"].append({
                    "name": method_name,
                    "signature": impl["signature"],
                    "description": impl.get("description", ""),
                    "visibility": "private",
                    "line": impl["line"],
                    "isStatic": False,
                    "isVirtual": False,
                    "calls": impl.get("calls", []),
                })

    return {
        "path": rel_path,
        "moduleId": module_id,
        "description": file_desc,
        "namespaces": namespaces,
        "includes": includes,
        "linesOfCode": len(lines),
        "classes": classes,
        "freeFunctions": free_functions,
    }


def main():
    parser = argparse.ArgumentParser(description="Extract C++ symbols from Cangjie compiler")
    parser.add_argument("--source-dir", required=True, help="Path to cangjie_compiler root")
    parser.add_argument("--output-dir", default=None, help="Output directory for JSON files (default: stdout)")
    parser.add_argument("--module", default=None, help="Only process specific module")
    args = parser.parse_args()

    source_root = Path(args.source_dir).resolve()
    src_dir = source_root / "src"
    include_dir = source_root / "include" / "cangjie"

    if not src_dir.exists():
        print(f"Error: {src_dir} not found", file=sys.stderr)
        sys.exit(1)

    # Collect all .cpp and .h files
    files = []
    for ext in ("*.cpp", "*.h"):
        files.extend(src_dir.rglob(ext))
    if include_dir.exists():
        for ext in ("*.h",):
            files.extend(include_dir.rglob(ext))

    # Filter by module if specified
    if args.module:
        target_dirs = [k for k, v in MODULE_MAP.items() if v == args.module]
        files = [f for f in files if any(d in f.parts for d in target_dirs)]

    files.sort()
    results = {}

    for filepath in files:
        result = process_file(filepath, source_root)
        if result and (result["classes"] or result["freeFunctions"]):
            mid = result["moduleId"]
            if mid not in results:
                results[mid] = []
            results[mid].append(result)

    if args.output_dir:
        out_dir = Path(args.output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        for module_id, file_results in results.items():
            out_file = out_dir / f"{module_id}.json"
            with open(out_file, "w", encoding="utf-8") as f:
                json.dump({"moduleId": module_id, "files": file_results},
                          f, ensure_ascii=False, indent=2)
        # Summary
        total_files = sum(len(v) for v in results.values())
        total_classes = sum(len(fr["classes"]) for frs in results.values() for fr in frs)
        total_methods = sum(
            len(m) for frs in results.values() for fr in frs
            for c in fr["classes"] for m in [c["methods"]]
        )
        total_funcs = sum(len(fr["freeFunctions"]) for frs in results.values() for fr in frs)
        print(f"Extracted: {total_files} files, {total_classes} classes, "
              f"{total_methods} methods, {total_funcs} free functions across {len(results)} modules")
    else:
        json.dump(results, sys.stdout, ensure_ascii=False, indent=2)

    return 0


if __name__ == "__main__":
    sys.exit(main())
