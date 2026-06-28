# PR 778 最新提交（18d63d6f）增量评审问题清单

说明：仅基于该 PR **最近一次 commit** 的增量修改进行审查；以下问题按“1、文件路径 2、行号 3、意见内容”记录。

1、文件路径：`include/cangjie/Basic/DiagRefactor/DiagnosticDriver.def`  
2、行号：33  
3、意见内容：`driver_warning_not_object_file` 的提示文案固定为 “Not a .o file ...”，但本次提交已新增对 COFF 对象文件 `.obj` 的输入与输出支持（例如 `TempFileManager::GetObjSuffix()` 在 Windows 返回 `.obj`，`ProcessInputs` 也接受 `obj` 扩展名）。建议将该诊断改为更通用的“Not an object file (.o/.obj)”或新增单独的 `.obj` 提示，避免在 Windows 场景下提示误导。

1、文件路径：`include/cangjie/Basic/DiagRefactor/DiagnosticDriver.def`  
2、行号：36  
3、意见内容：新增告警 `driver_invalid_compile_target` 文案末尾缺少句号，且整体表述偏口语、较长。建议统一风格（首字母大写、补全标点），并明确“仅当 `--output-type=obj` 时生效，否则忽略”。

1、文件路径：`include/cangjie/Driver/TempFileInfo.h`  
2、行号：44-45  
3、意见内容：`TempFileKind::O_OBJ/T_OBJ` 的注释写死为 “.o(binary object) file”，但 Windows 下对象文件后缀为 `.obj`。建议注释同步更新为 “.o/.obj” 或 “object file”，保持代码与注释一致。

1、文件路径：`include/cangjie/Option/Options.inc`  
2、行号：167  
3、意见内容：`output_type_list` 中 `VALUE("obj", "emit obj", ...)` 的帮助文案过于含糊（“obj”不直观）。建议改为 “emit object file (.o/.obj)” 或类似更清晰表述，减少 CLI 帮助信息歧义。

1、文件路径：`include/cangjie/Option/Options.inc`  
2、行号：547-549  
3、意见内容：`--compile-target` 的 help 文案为 “Specify compile target for obj”，语义偏模糊（“for obj”不明确是“生成 obj 时用于标注最终产物类型/用途”）。建议补充更清楚的描述（例如“Specify the intended final artifact when emitting obj”），并可在 help 中提示仅 `--output-type=obj` 时有效（Confirm 与新增告警一致）。

1、文件路径：`src/Option/Option.cpp`  
2、行号：691-693（关联诊断定义见 `DiagnosticDriver.def:33`）  
3、意见内容：当输入为 `.obj` 且路径校验后扩展名不匹配时，仍复用 `driver_warning_not_object_file`（当前文案为 “Not a .o file ...”）。这会在 `.obj` 场景下产生明显不准确提示；建议配合诊断文案一起修正。

1、文件路径：`src/Option/Option.cpp`  
2、行号：654  
3、意见内容：注释字符串包含反斜杠：`` `-O0`\`--apc` ``，阅读体验较差且疑似为误写/转义残留。建议改为更清晰的表达（例如 `` `-O0`, `--apc` ``）。

1、文件路径：`src/Option/OptionAction.cpp`  
2、行号：844-846  
3、意见内容：`Options::ID::OUTPUT_TYPE` 的 lambda 结尾 `return true;` 缩进明显异常（相比同文件其他分支/返回语句）。虽然不影响编译，但会影响代码风格一致性与可读性，建议对齐缩进。

1、文件路径：`src/Driver/Toolchains/Gnu.cpp`  
2、行号：414-427  
3、意见内容：`Gnu::ProcessGeneration` 在 `driverOptions.outputMode == OBJ` 时，当 `codegenOutputBCNum <= 1` 直接调用 `GenerateObjTool(objFiles)` 并返回。这里的判定只统计“非 foreign 的 codegen 输出数量”，但 `objFiles` 仍可能包含**多个对象文件**（例如 1 个编译产物 + 多个 `isForeignInput` 的输入对象）。结合 `ToolChain::GenerateObjTool` 当前实现仅复制 `objFiles[0]`，会导致其余对象文件被静默忽略，输出的 `.o/.obj` 不完整，偏离“把 obj 作为后续步骤输入”的意图。建议至少补充校验并报错，或在多对象场景走 `PerformPartialLinkAndContinue` 生成单一 obj（或改造 `GenerateObjTool` 支持合并/选择策略）。

1、文件路径：`src/Driver/Toolchains/ToolChain.cpp`  
2、行号：288-306  
3、意见内容：`ToolChain::GenerateObjTool` 仅以 `objFiles[0]` 作为源文件进行 `CacheCopy` 到最终输出（`TempFileKind::O_OBJ`），完全忽略 `objFiles[1..]`。如果上层传入多个对象文件（见 `Gnu::ProcessGeneration`/`MachO::ProcessGeneration` 的新增 OBJ 分支），将造成输出不符合预期。建议明确只支持单对象并在上游保证/校验，或在此处实现合并逻辑。

1、文件路径：`src/FrontendTool/FrontendTool.cpp`  
2、行号：86-89  
3、意见内容：注释写为“.cj file input or .o file is required”，但本次提交已支持 Windows `.obj`。建议注释同步更新为 “.o/.obj” 或更通用 “object file”，避免文档/注释与行为不一致。

1、文件路径：`src/FrontendTool/FrontendTool.cpp`  
2、行号：131-132  
3、意见内容：注释 “`.cjo is same as .xx`” 表述不清晰（“.xx” 语义不明）。建议补充明确说明 `.cjo` 与何种产物/后缀“等价”，以及为何在仅输入 object 的模式下需要把某些 `cangjie-` 前缀库转为 `indirectBuiltinDependencies`。

1、文件路径：`src/Driver/Toolchains/MachO.cpp`  
2、行号：62  
3、意见内容：单独一行注释 `// TempFileKind::O_STATICLIB` 信息冗余（下一行已明确使用 `TempFileKind::O_STATICLIB`），且可能是临时代码残留。建议删除或替换为解释“为何使用 CreateNewFileInfoWrapper”这类有信息量的注释。

