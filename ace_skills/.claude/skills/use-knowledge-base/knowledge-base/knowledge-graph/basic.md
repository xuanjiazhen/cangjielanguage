# Basic (基础设施) — 类关系图

```mermaid
classDiagram
    class Diagnostic {
        <<class>>
        +kind()
        +IsValid()
        +GetBegin()
        +GetEnd()
        +GetErrorMessage()
        +GetDiagCategory()
        +GetDiagKind()
        +HandleBadOtherHints()
        -5 private methods
    }
    class DiagnosticEngine {
        <<class>>
        +DiagnosticEngine()
        +DiagnosticEngine()
        +~DiagnosticEngine()
        +SetIsEmitter()
        +SetDisableWarning()
        +HasSourceManager()
        +GetIsEmitter()
        +SetIsDumpErrCnt()
        -4 private methods
    }
    class DiagnosticEmitterImpl {
        +Emit()
        -23 private methods
    }
    class DiagnosticEngineImpl {
        +SetSourceManager()
        +GetSourceManager()
        +AddMacroCallNote()
        +Prepare()
        +Commit()
        +ClearTransaction()
        +ConvertArgsToDiagMessage()
        +RegisterHandler()
    }
    class DiagnosticBuilder {
        <<class>>
        +DiagnosticBuilder()
        +DiagnosticBuilder()
        +myDiag()
        +myDiag()
        +AddNote()
        +AddHint()
        +AddHint()
        +AddHint()
    }
    class DiagnosticJsonFormatter {
        <<class>>
        +FormatDiagnosticToJson()
        +FormatDiagnosticCountToJsonString()
        +DiagnosticJsonFormatter()
        +DiagnosticJsonFormatter()
        -11 private methods
    }
    class CompilerDiagnosticHandler {
        <<class>>
        +EmitCategoryDiagnostics()
        +EmitCategoryDiagnosticInfos()
        +EmitDiagnoseGroup()
        +EmitDiagnosesInJson()
        +EmitDiagnose()
        +GetDiagnosticInfo()
        +SaveDiagnostics()
        +CanBeEmitted()
        -1 private methods
    }
    DiagnosticHandler <|-- CompilerDiagnosticHandler
    class StringConvertor {
        +Normalize()
        +Recover()
        +UTF8ToCodepoint()
        +CodepointToUTF8()
        +GetUnicodeAndToUTF8()
        +EscapeToJsonString()
        +GetStringEncoding()
        +GBKToUTF8()
    }
    class SourceManager {
        <<class>>
        +SourceManager()
        +SourceManager()
        +GetNumberOfFiles()
        +IsSourceFileExist()
        +GetLineEnd()
        +AppendSource()
        +AddComments()
    }
    class DiagnosticCache {
        <<class>>
        +DiagnosticCache()
        +ToExclude()
        +BackUp()
        +Restore()
        +ExtractKey()
        +NoError()
    }
    class InteropCJPackageConfigReader {
        +Parse()
        +GetPackage()
        +GetApiStrategy()
        +GetGenericTypeStrategy()
        +Validate()
    }
    class Position {
        <<struct>>
        -5 private methods
    }
    class SubDiagnostic {
        <<struct>>
        -4 private methods
    }
    class ColorSingleton {
        -2 private methods
    }
    class DiagnosticEmitter {
        +~DiagnosticEmitter()
        +Emit()
    }
    class DiagArgument {
        <<struct>>
        +DiagArgument()
        +~DiagArgument()
    }
    class DiagnosticHandler {
        <<class>>
        +SetPrevDiag()
        +HasPrevDiag()
    }
    class StashDisableDiagnoseStatus {
        +StashDisableDiagnoseStatus()
        +~StashDisableDiagnoseStatus()
    }
    class Range {
        -1 private methods
    }
    class IntegratedString {
        -1 private methods
    }
    class DiagHelp {
        -1 private methods
    }
    class ClassMapping {
        -1 private methods
    }
    class Source {
        <<struct>>
        -1 private methods
    }
    class ErrorData {
        <<struct>>
    }
    class CollectedInfo {
        <<struct>>
    }
```

## 源文件

共 20 个文件。主要文件：

- `include/cangjie/Basic/DiagnosticEngine.h` (19 classes, 0 functions)
- `src/Basic/InteropCJPackageConfigReader.cpp` (0 classes, 22 functions)
- `include/cangjie/Basic/InteropCJPackageConfigReader.h` (5 classes, 0 functions)
- `src/Basic/DiagnosticEmitterImpl.h` (5 classes, 0 functions)
- `include/cangjie/Basic/Print.h` (0 classes, 13 functions)
- `src/Basic/DiagnosticEmitter.cpp` (0 classes, 8 functions)
- `src/Basic/DiagnosticEngine.cpp` (1 classes, 5 functions)
- `src/Basic/Display.cpp` (0 classes, 8 functions)
- `include/cangjie/Basic/SourceManager.h` (2 classes, 0 functions)
- `src/Basic/StringConvertor.cpp` (0 classes, 6 functions)
- `include/cangjie/Basic/Utils.h` (1 classes, 1 functions)
- `include/cangjie/Basic/Color.h` (1 classes, 0 functions)
- `include/cangjie/Basic/DiagnosticEmitter.h` (1 classes, 0 functions)
- `include/cangjie/Basic/DiagnosticJsonFormatter.h` (1 classes, 0 functions)
- `include/cangjie/Basic/Position.h` (1 classes, 0 functions)
- `include/cangjie/Basic/StringConvertor.h` (1 classes, 0 functions)
- `src/Basic/DiagnosticEngineImpl.h` (1 classes, 0 functions)
- `include/cangjie/Basic/Display.h` (0 classes, 1 functions)
- `src/Basic/DiagnosticEngineImpl.cpp` (0 classes, 1 functions)
- `src/Basic/Version.cpp` (0 classes, 1 functions)
