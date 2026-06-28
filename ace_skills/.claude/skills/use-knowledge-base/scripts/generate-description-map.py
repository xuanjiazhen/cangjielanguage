#!/usr/bin/env python3
"""Generate description-map.json from extracted C++ symbols and knowledge base.

Scans extracted JSON data, applies naming-rule-based inference and hardcoded
descriptions to produce a mapping file for the HTML wiki generator.

Usage:
    python3 generate-description-map.py --extracted-dir ./scripts/.extracted
"""

import argparse, json, re, sys
from pathlib import Path
from collections import defaultdict


DIRECTORY_DESCRIPTIONS = {
    # CHIR subdirectories
    "chir/Optimization": "CHIR 优化 pass，包括去虚化、内联、常量传播、死代码消除等",
    "chir/AST2CHIR": "AST 到 CHIR 的转换，将类型检查后的 AST 降级为高层中间表示",
    "chir/AST2CHIR/TranslateASTNode": "AST 节点翻译，将各类 AST 节点转换为对应的 CHIR 指令",
    "chir/AST2CHIR/CollectLocalConstDecl": "收集局部常量声明，为 AST 到 CHIR 转换做准备",
    "chir/Analysis": "CHIR 分析 pass，包括调用图、别名分析、逃逸分析等",
    "chir/IR": "CHIR 中间表示核心数据结构，包括指令、基本块、函数等",
    "chir/IR/Type": "CHIR 类型系统，定义 CHIR 层面的类型表示",
    "chir/IR/Expression": "CHIR 表达式节点定义",
    "chir/IR/Value": "CHIR 值节点定义",
    "chir/Transformation": "CHIR 变换 pass，包括虚表生成、闭包转换等结构变换",
    "chir/Transformation/GenerateVTable": "虚函数表生成，为类层次结构构建虚表布局",
    "chir/Checker": "CHIR 校验器，验证 CHIR 的结构正确性和类型一致性",
    "chir/Interpreter": "CHIR 解释器，用于编译期常量求值和宏展开",
    "chir/Serializer": "CHIR 序列化，将 CHIR 写入/读取二进制格式 (BCHIR)",
    "chir/Utils": "CHIR 工具函数，包括遍历器、打印器等辅助设施",
    "chir/Utils/Visitor": "CHIR 访问者模式实现，用于遍历 CHIR 结构",
    # Sema subdirectories
    "sema/Desugar": "语法糖解糖，将高级语法结构转换为更基础的 AST 表示",
    "sema/Desugar/AfterTypeCheck": "类型检查后的解糖，处理需要类型信息的语法糖转换",
    "sema/TypeCheckExpr": "表达式类型检查，对各类表达式进行类型推断和验证",
    "sema/GenericInstantiation": "泛型实例化，将泛型类型和函数特化为具体类型版本",
    "sema/InheritanceChecker": "继承检查，验证类继承关系、接口实现的正确性",
    "sema/LegalityOfUsage": "使用合法性检查，验证符号的可见性、可访问性等约束",
    "sema/NativeFFI": "原生外部函数接口，处理与 C/Java/ObjC 的互操作",
    "sema/NativeFFI/Java/AfterTypeCheck": "Java FFI 类型检查后处理，生成 Java 互操作桥接代码",
    "sema/NativeFFI/Java/BeforeTypeCheck": "Java FFI 类型检查前处理，准备 Java 互操作声明",
    "sema/NativeFFI/Java/TypeCheck": "Java FFI 类型检查，验证 Java 互操作类型兼容性",
    "sema/NativeFFI/Java/JavaCodeGenerator": "Java 代码生成器，生成 Java 侧的桥接代码",
    "sema/NativeFFI/ObjC/AfterTypeCheck/Interop": "ObjC 互操作类型检查后处理",
    "sema/NativeFFI/ObjC/BeforeTypeCheck": "ObjC FFI 类型检查前处理",
    "sema/NativeFFI/ObjC/TypeCheck": "ObjC FFI 类型检查",
    "sema/NativeFFI/ObjC/Utils": "ObjC FFI 工具函数",
    "sema/NativeFFI/ObjC/ObjCCodeGenerator": "ObjC 代码生成器，生成 ObjC 侧的桥接代码",
    "sema/Test": "语义分析测试辅助，包括测试框架相关的语义处理",
    "sema/Plugin": "编译器插件系统，支持用户自定义的语义分析扩展",
    "sema/CJMP": "仓颉宏处理器 (Cangjie Macro Processor)，处理编译期宏展开",
    "sema/FFI": "外部函数接口通用处理",
    # CodeGen subdirectories
    "codegen/Base": "代码生成基础设施，包括类型映射、表达式分发等核心组件",
    "codegen/Base/CGTypes": "代码生成类型映射，将仓颉类型转换为 LLVM IR 类型",
    "codegen/Base/ExprDispatcher": "表达式分发器，将不同类型的表达式路由到对应的代码生成逻辑",
    "codegen/CJNative": "仓颉原生后端代码生成，生成 CJNative 目标代码",
    "codegen/CJNative/CGTypes": "CJNative 后端类型映射",
    "codegen/Utils": "代码生成工具函数",
    "codegen/IncrementalGen": "增量代码生成，支持只重新生成变更部分的代码",
    # Driver subdirectories
    "driver/Backend": "编译后端驱动，协调代码生成和链接过程",
    "driver/Toolchains": "工具链抽象，封装不同平台的编译工具链配置",
    "driver/Toolchains/CJNATIVE": "CJNative 工具链，配置仓颉原生编译的工具链参数",
    # Parse subdirectories
    "parse/NativeFFI": "原生 FFI 语法解析，处理外部函数声明的语法",
    "parse/NativeFFI/Java": "Java FFI 语法解析",
    "parse/NativeFFI/ObjC": "ObjC FFI 语法解析",
    # Modules subdirectories
    "modules/ASTSerialization": "AST 序列化，将 AST 写入/读取模块文件用于增量编译和模块导入",
    # Utils subdirectories
    "utils/StdUtils": "标准库工具函数",
}

CLASS_DESCRIPTIONS = {
    "Devirtualization": "去虚拟化优化 pass，将可确定目标类型的虚调用改为直接调用",
    "DeadCodeElimination": "死代码消除优化 pass，移除不可达或无副作用的代码",
    "Inliner": "内联优化 pass，将小函数的函数体内联到调用点",
    "ConstantPropagation": "常量传播优化 pass，将编译期可确定的值直接替换",
    "TypeChecker": "类型检查器，负责声明/表达式/模式等的类型检查与推断",
    "TypeManager": "类型管理器，管理类型系统中的类型实例和类型关系",
    "AST2CHIR": "AST 到 CHIR 的主转换器，遍历 AST 节点生成对应 CHIR 指令",
    "GenericInstantiationManager": "泛型实例化管理器，处理泛型类型和函数的特化实例化",
    "CallGraph": "调用图，记录函数间的调用关系用于过程间分析",
    "AliasAnalysis": "别名分析，判断两个指针是否可能指向同一内存位置",
    "EscapeAnalysis": "逃逸分析，判断对象是否逃逸出当前作用域",
    "CHIRBuilder": "CHIR 构建器，提供创建 CHIR 指令和基本块的便捷接口",
    "CHIRModule": "CHIR 模块，表示一个编译单元的完整 CHIR 表示",
    "CHIRFunction": "CHIR 函数，表示一个函数的 CHIR 中间表示",
    "BasicBlock": "基本块，CHIR 控制流图的基本单元",
    "Instruction": "CHIR 指令基类，所有 CHIR 指令的抽象基类",
    "CGModule": "代码生成模块，管理一个编译单元的 LLVM IR 生成",
    "CGFunction": "代码生成函数，管理一个函数的 LLVM IR 生成",
    "ExprEmitter": "表达式发射器，将 CHIR 表达式转换为 LLVM IR",
    "StmtEmitter": "语句发射器，将 CHIR 语句转换为 LLVM IR",
    "TypeConverter": "类型转换器，将仓颉类型映射为 LLVM IR 类型",
    "Lexer": "词法分析器，将源代码字符流转换为 Token 序列",
    "LexerImpl": "词法分析器实现，Lexer 的内部实现类",
    "Parser": "语法分析器，将 Token 序列解析为抽象语法树",
    "ASTContext": "AST 上下文，管理 AST 节点的内存分配和生命周期",
    "Node": "AST 节点基类，所有 AST 节点的抽象基类",
    "Decl": "声明节点基类，表示各种声明（变量、函数、类等）",
    "Expr": "表达式节点基类，表示各种表达式",
    "Stmt": "语句节点基类，表示各种语句",
    "Type": "类型节点基类，表示类型系统中的类型",
    "Token": "词法单元，携带 Token 类型和源码位置信息",
    "SourceLocation": "源码位置，记录文件、行、列信息",
    "SourceRange": "源码范围，记录起止位置",
    "Diagnostic": "诊断信息，表示编译器的错误/警告/提示消息",
    "DiagnosticEngine": "诊断引擎，管理诊断信息的收集和报告",
    "CompilationInstance": "编译实例，管理一次完整编译过程的状态",
    "CompileStrategy": "编译策略，决定编译流程的配置和优化级别",
    "ModuleManager": "模块管理器，管理模块的加载、解析和依赖关系",
    "PackageUnit": "包单元，表示一个仓颉包的编译单元",
    "Mangler": "名称修饰器，将符号名转换为链接器可用的修饰名",
    "Demangler": "名称反修饰器，将修饰名还原为可读的符号名",
    "MacroExpander": "宏展开器，执行编译期宏的展开和求值",
    "InheritanceChecker": "继承检查器，验证类继承和接口实现的正确性",
    "VTableBuilder": "虚表构建器，为类层次结构生成虚函数表布局",
    "ClosureConverter": "闭包转换器，将闭包表达式转换为显式的闭包对象",
    "PatternMatcher": "模式匹配器，处理 match 表达式的模式匹配逻辑",
    "Collector": "语义信息收集器，收集类型、符号等语义信息",
    "Walker": "AST 遍历器，提供深度优先遍历 AST 的机制",
    "Searcher": "AST 搜索器，在 AST 中搜索特定节点",
    "CHIRPrinter": "CHIR 打印器，将 CHIR 输出为可读的文本格式",
    "CHIRVerifier": "CHIR 校验器，验证 CHIR 的结构完整性和类型一致性",
    "Serializer": "序列化器，将数据结构写入二进制格式",
    "Deserializer": "反序列化器，从二进制格式读取数据结构",
    "CHIRInterpreter": "CHIR 解释器，解释执行 CHIR 用于编译期求值",
}

NAME_PATTERNS = [
    (r"DeadCode", "死代码消除"),
    (r"Devirtualiz", "去虚拟化"),
    (r"Inline", "内联优化"),
    (r"ConstProp|ConstantPropagation", "常量传播"),
    (r"TypeCheck", "类型检查"),
    (r"Desugar", "解糖处理"),
    (r"Generic.*Instantiat|Instantiat.*Generic", "泛型实例化"),
    (r"Deserializ", "反序列化"),
    (r"Serializ", "序列化"),
    (r"VTable", "虚函数表"),
    (r"Demangle", "名称反修饰"),
    (r"Mangle", "名称修饰"),
    (r"CodeGen|Codegen", "代码生成"),
    (r"Parse", "语法解析"),
    (r"Lex", "词法分析"),
    (r"Diagnostic", "诊断信息"),
    (r"Visitor|Walker", "遍历器"),
    (r"Builder", "构建器"),
    (r"Manager", "管理器"),
    (r"Checker", "检查器"),
    (r"Resolver", "解析器"),
    (r"Collector", "收集器"),
    (r"Optimizer|Optimization", "优化"),
    (r"Transform", "变换"),
    (r"Emit", "生成/发射"),
    (r"Clone", "克隆"),
    (r"Create", "创建"),
    (r"Dump", "调试输出"),
    (r"Print", "打印输出"),
]


def extract_subdir(file_path: str):
    """Extract subdirectory relative to module from a file path.

    Examples:
        "src/CHIR/Optimization/Devirt.cpp" -> "Optimization"
        "include/cangjie/CHIR/Analysis/CallGraph.h" -> "Analysis"
        "src/Sema/Desugar/AfterTypeCheck/Foo.cpp" -> "Desugar/AfterTypeCheck"
        "src/CHIR/CHIRModule.cpp" -> None (no subdirectory)
    """
    parts = file_path.replace("\\", "/").split("/")

    module_start = None
    for i, p in enumerate(parts):
        if p == "src" and i + 1 < len(parts):
            module_start = i + 1
            break
        if p == "cangjie" and i + 1 < len(parts):
            module_start = i + 1
            break

    if module_start is None or module_start + 1 >= len(parts):
        return None

    # parts[module_start] is the module dir (CHIR, Sema, etc.)
    # parts[module_start+1:-1] is the subdirectory path
    subdir_parts = parts[module_start + 1:-1]  # exclude module dir and filename
    if not subdir_parts:
        return None
    return "/".join(subdir_parts)


def infer_description(name: str) -> str:
    """Try to infer a description from the symbol name using patterns."""
    for pattern, desc in NAME_PATTERNS:
        if re.search(pattern, name, re.IGNORECASE):
            return desc
    return ""


def main():
    parser = argparse.ArgumentParser(description="Generate description-map.json")
    parser.add_argument("--extracted-dir", required=True)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    extracted = Path(args.extracted_dir).resolve()
    if args.output:
        output = Path(args.output).resolve()
    else:
        output = Path(__file__).resolve().parent / "description-map.json"

    # Collect all symbols
    directories = {}  # "module/subdir" -> file count
    classes = {}      # class_name -> description (from doxygen)
    functions = {}    # func_name -> description
    methods = {}      # "Class::Method" -> description

    for f in sorted(extracted.glob("*.json")):
        with open(f, encoding="utf-8") as fh:
            data = json.load(fh)
        mid = data.get("moduleId", f.stem)
        if mid == "unknown":
            continue

        for file_entry in data.get("files", []):
            fpath = file_entry.get("path", "")
            subdir = extract_subdir(fpath)
            if subdir:
                key = f"{mid}/{subdir}"
                if key not in directories:
                    directories[key] = 0
                directories[key] += 1

            for c in file_entry.get("classes", []):
                cname = c["name"]
                desc = c.get("description", "")
                # Keep first non-empty description found
                if cname not in classes or (not classes[cname] and desc):
                    classes[cname] = desc

                for m in c.get("methods", []):
                    qname = f"{cname}::{m['name']}"
                    mdesc = m.get("description", "")
                    if qname not in methods or (not methods[qname] and mdesc):
                        methods[qname] = mdesc

            for fn in file_entry.get("freeFunctions", []):
                fname = fn["name"]
                desc = fn.get("description", "")
                if fname not in functions or (not functions[fname] and desc):
                    functions[fname] = desc

    # Apply hardcoded directory descriptions
    dir_result = {}
    for key in sorted(directories.keys()):
        dir_result[key] = DIRECTORY_DESCRIPTIONS.get(key, "")

    # Apply hardcoded class descriptions (fallback)
    cls_result = {}
    for cname in sorted(classes.keys()):
        desc = classes[cname]
        if not desc:
            desc = CLASS_DESCRIPTIONS.get(cname, "")
        if not desc:
            desc = infer_description(cname)
        cls_result[cname] = desc

    # Apply naming inference for functions
    fn_result = {}
    for fname in sorted(functions.keys()):
        desc = functions[fname]
        if not desc:
            desc = infer_description(fname)
        fn_result[fname] = desc

    # Methods: keep doxygen descriptions only (too many to hardcode)
    meth_result = {}
    for qname in sorted(methods.keys()):
        desc = methods[qname]
        if desc:
            meth_result[qname] = desc

    result = {
        "directories": dir_result,
        "classes": cls_result,
        "functions": fn_result,
        "methods": meth_result,
    }

    output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    # Stats
    dir_filled = sum(1 for v in dir_result.values() if v)
    cls_filled = sum(1 for v in cls_result.values() if v)
    fn_filled = sum(1 for v in fn_result.values() if v)
    meth_filled = len(meth_result)
    print(f"Generated {output}")
    print(f"  Directories: {dir_filled}/{len(dir_result)} with descriptions")
    print(f"  Classes: {cls_filled}/{len(cls_result)} with descriptions")
    print(f"  Functions: {fn_filled}/{len(fn_result)} with descriptions")
    print(f"  Methods: {meth_filled} with descriptions")


if __name__ == "__main__":
    main()
