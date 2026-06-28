# Driver (编译驱动) — 类关系图

```mermaid
classDiagram
    class ToolChain {
        +driver()
        +InitializeLibraryPaths()
        +PrepareDependencyPath()
        +ProcessGeneration()
        -19 private methods
    }
    class Gnu {
        +ToolChain()
        +~Gnu()
        -18 private methods
    }
    ToolChain <|-- Gnu
    class MachO {
        +ToolChain()
        +~MachO()
        +ProcessGeneration()
        +PrepareDependencyPath()
        +InitializeLibraryPaths()
        -12 private methods
    }
    ToolChain <|-- MachO
    class TempFileManager {
        +TempFileManager()
        +Init()
        +CreateNewFileInfo()
        +GetTempFolder()
        +DeleteTempFiles()
        +IsDeleted()
        -10 private methods
    }
    class Tool {
        +~Tool()
        +AppendArg()
        +AppendArg()
        +AppendArg()
        +AppendArg()
        +AppendArg()
        +AppendMultiArgs()
        +AppendMultiArgs()
        -3 private methods
    }
    class MinGW_CJNATIVE {
        +~MinGW_CJNATIVE()
        -12 private methods
    }
    Gnu <|-- MinGW_CJNATIVE
    class CJNATIVEBackend {
        <<class>>
        +Backend()
        +~CJNATIVEBackend()
        -10 private methods
    }
    Backend <|-- CJNATIVEBackend
    class DriverOptions {
        +DriverOptions()
        +~DriverOptions()
        +ReprocessObfuseOption()
        -8 private methods
    }
    class Android_CJNATIVE {
        +Linux_CJNATIVE()
        +~Android_CJNATIVE()
        -6 private methods
    }
    Linux_CJNATIVE <|-- Android_CJNATIVE
    class Linux_CJNATIVE {
        +Gnu()
        +~Linux_CJNATIVE()
        -5 private methods
    }
    Gnu <|-- Linux_CJNATIVE
    class Ohos_CJNATIVE {
        +Linux_CJNATIVE()
        +~Ohos_CJNATIVE()
        -5 private methods
    }
    Linux_CJNATIVE <|-- Ohos_CJNATIVE
    class GCCPathScanner {
        <<class>>
        +tripleTarget()
        +~GCCPathScanner()
        +Scan()
        +StrToGCCVersion()
        -2 private methods
    }
    class Backend {
        <<class>>
        +driver()
        +Generate()
        -3 private methods
    }
    class Driver {
        +Driver()
        +ParseArgs()
        +EnvironmentSetup()
        +ExecuteCompilation()
        +InvokeCompileToolchain()
    }
    class IOS_CJNATIVE {
        +Darwin_CJNATIVE()
        +~IOS_CJNATIVE()
        -3 private methods
    }
    Darwin_CJNATIVE <|-- IOS_CJNATIVE
    class Darwin_CJNATIVE {
        +MachO()
        +~Darwin_CJNATIVE()
        -2 private methods
    }
    MachO <|-- Darwin_CJNATIVE
    class Job {
        +~Job()
        +Assemble()
        +Execute()
    }
    class ThreadFuture {
        +ThreadFuture()
        +GetState()
    }
    ToolFuture <|-- ThreadFuture
    class WindowsProcessFuture {
        +WindowsProcessFuture()
        +GetState()
    }
    ToolFuture <|-- WindowsProcessFuture
    class LinuxProcessFuture {
        +LinuxProcessFuture()
        +GetState()
    }
    ToolFuture <|-- LinuxProcessFuture
    class ToolFuture {
        +GetState()
    }
    class ErrorFuture {
        +GetState()
    }
    ToolFuture <|-- ErrorFuture
```

## 源文件

共 27 个文件。主要文件：

- `src/Driver/ToolOptions.cpp` (0 classes, 23 functions)
- `include/cangjie/Driver/ToolFuture.h` (5 classes, 0 functions)
- `include/cangjie/Driver/Toolchains/GCCPathScanner.h` (3 classes, 0 functions)
- `src/Driver/TempFileManager.cpp` (0 classes, 8 functions)
- `include/cangjie/Driver/Tool.h` (2 classes, 1 functions)
- `src/Driver/Driver.cpp` (0 classes, 4 functions)
- `src/Driver/Utils.cpp` (0 classes, 4 functions)
- `include/cangjie/Driver/Backend/Backend.h` (1 classes, 0 functions)
- `include/cangjie/Driver/Backend/CJNATIVEBackend.h` (1 classes, 0 functions)
- `include/cangjie/Driver/Driver.h` (1 classes, 0 functions)
- `include/cangjie/Driver/DriverOptions.h` (1 classes, 0 functions)
- `include/cangjie/Driver/TempFileInfo.h` (1 classes, 0 functions)
- `include/cangjie/Driver/TempFileManager.h` (1 classes, 0 functions)
- `include/cangjie/Driver/Toolchains/ToolChain.h` (1 classes, 0 functions)
- `src/Driver/Job.h` (1 classes, 0 functions)
- `src/Driver/Tool.cpp` (0 classes, 3 functions)
- `src/Driver/Toolchains/CJNATIVE/Android_CJNATIVE.h` (1 classes, 0 functions)
- `src/Driver/Toolchains/CJNATIVE/Darwin_CJNATIVE.h` (1 classes, 0 functions)
- `src/Driver/Toolchains/CJNATIVE/IOS_CJNATIVE.h` (1 classes, 0 functions)
- `src/Driver/Toolchains/CJNATIVE/Linux_CJNATIVE.h` (1 classes, 0 functions)
