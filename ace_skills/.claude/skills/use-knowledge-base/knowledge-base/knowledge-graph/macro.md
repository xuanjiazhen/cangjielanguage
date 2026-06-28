# Macro (宏展开) — 类关系图

```mermaid
classDiagram
    class NodeWriter {
        +ExportNode()
        -118 private methods
    }
    class MacroEvaluation {
        +InitThreadNum()
        +CreateMacroSrvProcess()
        +Evaluate()
        +EvalMacros()
        +ConvertTokensToString()
        +CreateMacroSrvProcess()
        +ExecuteEvalSrvTask()
        -39 private methods
    }
    class MacroEvalMsgSerializer {
        +SerializeDeflibMsg()
        +SerializeMacroCallMsg()
        +SerializeMacroCallResultMsg()
        +SerializeMultiCallsMsg()
        +SerializeExitMsg()
        +GetMacroMsgContenType()
        +DeSerializeDeflibMsg()
        +DeSerializeRangeFromCall()
    }
    class MacroProcMsger {
        +GetInstance()
        +~MacroProcMsger()
        +CloseMacroSrv()
        +SendMsgToSrv()
        +ReadMsgFromSrv()
        +ReadAllMsgFromSrv()
        +CloseClientResource()
        +SendMsgToClient()
        -5 private methods
    }
    class MacroCall {
        +MacroCall()
        +~MacroCall()
        +GetAnnotations()
        +ResolveMacroCall()
        +FindMacroDefMethod()
        +CheckParentContext()
        +DiagReport()
        +SetItemMacroContext()
        -5 private methods
    }
    class MacroExpansion {
        +Execute()
        +Execute()
        -8 private methods
    }
    class TestEntryConstructor {
        +TestEntryConstructor()
        +CheckTestSuite()
        +IsTestRegistrationFunction()
        -4 private methods
    }
    class RuntimeInit {
        +GetInstance()
        +InitRuntime()
        +CloseRuntime()
        +~RuntimeInit()
        -2 private methods
    }
    class MacroFormatter {
        <<class>>
        +PushIntoLines()
        +Produce()
        -3 private methods
    }
    class HeapParam {
        +~HeapParam()
    }
    class LogParam {
        +~LogParam()
    }
    class ConcurrencyParam {
        +~ConcurrencyParam()
    }
    class ConfigParam {
        +~ConfigParam()
    }
    class TestPackage {
        +TestPackage()
    }
    class TestModule {
        +TestModule()
    }
    class MacroCollector {
        <<struct>>
    }
    class ResetNotify {
        <<struct>>
    }
```

## 源文件

共 22 个文件。主要文件：

- `include/cangjie/Macro/InvokeConfig.h` (6 classes, 0 functions)
- `src/Macro/MacroEvaluation.cpp` (0 classes, 18 functions)
- `src/Macro/MacroProcess.cpp` (0 classes, 13 functions)
- `src/Macro/TestEntryConstructor.cpp` (0 classes, 13 functions)
- `src/Macro/MacroEvalMsgSerializer.cpp` (0 classes, 12 functions)
- `src/Macro/MacroEvaluationClient.cpp` (0 classes, 12 functions)
- `include/cangjie/Macro/TestEntryConstructor.h` (3 classes, 2 functions)
- `src/Macro/MacroCommon.cpp` (0 classes, 11 functions)
- `include/cangjie/Macro/InvokeUtil.h` (3 classes, 0 functions)
- `include/cangjie/Macro/MacroCall.h` (3 classes, 0 functions)
- `src/Macro/MacroEvaluationCJNative.cpp` (2 classes, 3 functions)
- `include/cangjie/Macro/MacroCommon.h` (2 classes, 1 functions)
- `src/Macro/MacroExpansion.cpp` (0 classes, 7 functions)
- `src/Macro/MacroUpdateInfo.h` (0 classes, 4 functions)
- `include/cangjie/Macro/MacroEvalMsgSerializer.h` (1 classes, 0 functions)
- `include/cangjie/Macro/MacroEvaluation.h` (1 classes, 0 functions)
- `include/cangjie/Macro/MacroExpansion.h` (1 classes, 0 functions)
- `include/cangjie/Macro/NodeSerialization.h` (1 classes, 0 functions)
- `src/Macro/InvokeUtilCJNative.cpp` (0 classes, 3 functions)
- `src/Macro/MacroCallResolve.cpp` (0 classes, 3 functions)
