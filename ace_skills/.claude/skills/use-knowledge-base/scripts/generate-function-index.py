#!/usr/bin/env python3
"""Generate Layer 7 (file-level) and Layer 8 (class/function-level) indexes
from extracted C++ symbols.

Reads per-module JSON from extract-cpp-symbols.py output and generates:
- knowledge-base/modules/files/{module_id}/index.json  (file-level)
- knowledge-base/modules/files/{module_id}/classes/{ClassName}.json  (class-level)
- knowledge-base/modules/files/{module_id}/functions.json  (free functions)
- Updates search-index.json with function/class keywords

Usage:
    python3 generate-function-index.py --extracted-dir ./extracted
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

KB_ROOT = Path(__file__).resolve().parent.parent / "knowledge-base"


def load_extracted(extracted_dir: Path) -> dict[str, dict]:
    """Load all extracted module JSON files."""
    modules = {}
    for f in sorted(extracted_dir.glob("*.json")):
        with open(f, encoding="utf-8") as fh:
            data = json.load(fh)
        mid = data.get("moduleId", f.stem)
        modules[mid] = data
    return modules


def generate_file_index(module_id: str, module_data: dict, out_dir: Path):
    """Generate Layer 7: file-level index for a module."""
    files_dir = out_dir / "modules" / "files" / module_id
    files_dir.mkdir(parents=True, exist_ok=True)

    file_entries = []
    for f in module_data.get("files", []):
        class_names = [c["name"] for c in f.get("classes", [])]
        func_names = [fn["name"] for fn in f.get("freeFunctions", [])]
        file_entries.append({
            "path": f["path"],
            "description": f.get("description", ""),
            "classes": class_names,
            "freeFunctions": func_names,
            "includes": f.get("includes", []),
        })

    index = {
        "moduleId": module_id,
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "fileCount": len(file_entries),
        "totalClasses": sum(len(e["classes"]) for e in file_entries),
        "totalFreeFunctions": sum(len(e["freeFunctions"]) for e in file_entries),
        "files": file_entries,
    }

    with open(files_dir / "index.json", "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=2)

    return files_dir


def generate_class_indexes(module_id: str, module_data: dict, files_dir: Path) -> list[dict]:
    """Generate Layer 8: class-level indexes."""
    classes_dir = files_dir / "classes"
    classes_dir.mkdir(parents=True, exist_ok=True)

    all_classes = []
    # Collect all classes across files, merge if same class appears in header + impl
    class_map: dict[str, dict] = {}

    for f in module_data.get("files", []):
        for c in f.get("classes", []):
            name = c["name"]
            if name in class_map:
                # Merge methods from impl file into header class
                existing = class_map[name]
                existing_method_names = {m["name"] for m in existing["methods"]}
                for m in c.get("methods", []):
                    if m["name"] not in existing_method_names:
                        existing["methods"].append(m)
                        existing_method_names.add(m["name"])
                if not existing.get("description") and c.get("description"):
                    existing["description"] = c["description"]
                if c.get("baseClasses"):
                    existing.setdefault("baseClasses", [])
                    for b in c["baseClasses"]:
                        if b not in existing["baseClasses"]:
                            existing["baseClasses"].append(b)
                existing.setdefault("implFiles", [])
                existing["implFiles"].append(f["path"])
            else:
                is_header = f["path"].endswith(".h")
                class_map[name] = {
                    "moduleId": module_id,
                    "className": name,
                    "type": c.get("type", "class"),
                    "headerFile": f["path"] if is_header else "",
                    "implFiles": [] if is_header else [f["path"]],
                    "description": c.get("description", ""),
                    "baseClasses": c.get("baseClasses", []),
                    "nestedTypes": c.get("nestedTypes", []),
                    "methods": c.get("methods", []),
                    "line": c.get("line", 0),
                }

    # Write each class with >= 1 method
    for name, cdata in sorted(class_map.items()):
        if len(cdata["methods"]) == 0 and not cdata["description"]:
            continue  # Skip trivial forward-decl-like classes

        # Sort methods: public first, then protected, then private
        vis_order = {"public": 0, "protected": 1, "private": 2}
        cdata["methods"].sort(key=lambda m: (vis_order.get(m.get("visibility", "public"), 3), m.get("line", 0)))

        safe_name = name.replace("::", "__").replace("<", "_").replace(">", "_")
        with open(classes_dir / f"{safe_name}.json", "w", encoding="utf-8") as fh:
            json.dump(cdata, fh, ensure_ascii=False, indent=2)

        all_classes.append({
            "name": name,
            "description": cdata["description"],
            "methodCount": len(cdata["methods"]),
            "publicMethods": len([m for m in cdata["methods"] if m.get("visibility") == "public"]),
        })

    return all_classes


def generate_functions_index(module_id: str, module_data: dict, files_dir: Path) -> list[dict]:
    """Generate free functions index for a module."""
    all_funcs = []
    seen = set()

    for f in module_data.get("files", []):
        for fn in f.get("freeFunctions", []):
            key = fn["name"]
            if key in seen:
                continue
            seen.add(key)
            all_funcs.append({
                "name": fn["name"],
                "signature": fn.get("signature", ""),
                "description": fn.get("description", ""),
                "file": f["path"],
                "line": fn.get("line", 0),
            })

    with open(files_dir / "functions.json", "w", encoding="utf-8") as fh:
        json.dump({
            "moduleId": module_id,
            "functionCount": len(all_funcs),
            "functions": all_funcs,
        }, fh, ensure_ascii=False, indent=2)

    return all_funcs


def update_search_index(modules_data: dict[str, dict], all_classes_map: dict, all_funcs_map: dict):
    """Add function/class names to search-index.json."""
    search_path = KB_ROOT / "search-index.json"
    if search_path.exists():
        with open(search_path, encoding="utf-8") as f:
            search_index = json.load(f)
    else:
        search_index = {"version": "2.0", "entries": []}

    # Remove old auto-generated entries
    entries = [e for e in search_index.get("entries", []) if not e.get("autoGenerated")]

    # Add class entries
    for module_id, classes in all_classes_map.items():
        for c in classes:
            if c["methodCount"] < 2:
                continue  # Skip trivial classes
            entries.append({
                "keywords": [c["name"], c["name"].lower()],
                "target": f"modules/files/{module_id}/classes/{c['name']}.json",
                "type": "class",
                "module": module_id,
                "description": c["description"][:100] if c["description"] else f"Class in {module_id}",
                "autoGenerated": True,
            })

    # Add significant function entries (with descriptions)
    for module_id, funcs in all_funcs_map.items():
        for fn in funcs:
            if not fn["description"]:
                continue
            entries.append({
                "keywords": [fn["name"], fn["name"].lower()],
                "target": f"modules/files/{module_id}/functions.json",
                "type": "function",
                "module": module_id,
                "description": fn["description"][:100],
                "autoGenerated": True,
            })

    search_index["entries"] = entries
    search_index["version"] = "2.0"
    search_index["lastUpdated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    with open(search_path, "w", encoding="utf-8") as f:
        json.dump(search_index, f, ensure_ascii=False, indent=2)

    return len(entries)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate function-level indexes")
    parser.add_argument("--extracted-dir", type=Path, required=True,
                        help="Directory with extracted module JSON files")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Knowledge base root (default: auto-detect)")
    args = parser.parse_args()

    out_dir = args.output_dir or KB_ROOT
    modules = load_extracted(args.extracted_dir)

    if not modules:
        print("No extracted data found", file=sys.stderr)
        return 1

    all_classes_map = {}
    all_funcs_map = {}
    total_classes = 0
    total_funcs = 0

    for module_id, module_data in sorted(modules.items()):
        if module_id == "unknown":
            continue

        files_dir = generate_file_index(module_id, module_data, out_dir)
        classes = generate_class_indexes(module_id, module_data, files_dir)
        funcs = generate_functions_index(module_id, module_data, files_dir)

        all_classes_map[module_id] = classes
        all_funcs_map[module_id] = funcs
        total_classes += len(classes)
        total_funcs += len(funcs)

        print(f"  {module_id}: {len(module_data.get('files', []))} files, "
              f"{len(classes)} classes, {len(funcs)} free functions")

    # Update search index
    entry_count = update_search_index(modules, all_classes_map, all_funcs_map)

    print(f"\nGenerated: {total_classes} class indexes, {total_funcs} function entries, "
          f"{entry_count} search entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
