# Option (编译选项) — 类关系图

```mermaid
classDiagram
    class GlobalOptions {
        +ParseFromArgs()
        +GenerateFrontendOptions()
        +GetCacheRelativeFilePath()
        +GenerateCachedPathName()
        +GenerateCachedPathNameForCodeGen()
        +GenerateNamesOfCachedDirAndFile()
        +GetHashedObjFileName()
        +UpdateCachedDirName()
        -42 private methods
    }
    Option <|-- GlobalOptions
    class OptionTable {
        <<class>>
        +frontendMode()
        +ParseArgs()
        +Usage()
        -6 private methods
    }
    class Info {
        -8 private methods
    }
    class WarningOptionMgr {
        +GetInstance()
        +CJC_ASSERT()
        +CJC_ASSERT()
        -3 private methods
    }
    class SanitizerCoverageOptions {
        <<struct>>
        -2 private methods
    }
    class Option {
        +ParseFromArgs()
    }
    class InputArgInstance {
        +~InputArgInstance()
    }
    class OptionArgInstance {
        +~OptionArgInstance()
    }
    class ArgList {
        +~ArgList()
    }
    class Path {
        <<struct>>
    }
    class OptionInfo {
        <<struct>>
    }
```

## 源文件

共 5 个文件。主要文件：

- `include/cangjie/Option/Option.h` (7 classes, 0 functions)
- `include/cangjie/Option/OptionTable.h` (7 classes, 0 functions)
- `src/Option/OptionAction.cpp` (0 classes, 20 functions)
- `src/Option/Option.cpp` (0 classes, 5 functions)
- `src/Option/OptionTable.cpp` (0 classes, 2 functions)
