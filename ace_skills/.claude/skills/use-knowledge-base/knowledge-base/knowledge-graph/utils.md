# Utils (工具库) — 类关系图

```mermaid
classDiagram
    class PSet {
        +commit()
        +commit()
        +commit()
        +clear()
        +clear()
        +commit()
        +checkIn()
        +checkOut()
    }
    class SipHash {
        +SipHash_2_4()
        +SipHash_2_4()
        +SipHash_2_4()
        +GetHashValue()
        -8 private methods
    }
    class Semaphore {
        +Get()
        +Release()
        +Acquire()
        +SetCount()
        +GetCount()
        -4 private methods
    }
    class ArrayRef {
        -9 private methods
    }
    class UserBase {
        +GetResult()
        +OutputResult()
        +WriteJson()
        +Enable()
        +IsEnable()
        +SetPackageName()
        +SetOutputDir()
        -2 private methods
    }
    class ProfileRecorder {
        +~ProfileRecorder()
        +SetPackageName()
        +SetOutputDir()
        +Enable()
        +RecordCodeInfo()
        +RecordCodeInfo()
        +GetResult()
    }
    class StringRef {
        -7 private methods
    }
    class Decompositions {
        -7 private methods
    }
    class UserTimer {
        +UserTimer()
        +OutputResult()
        +Start()
        +Stop()
        -3 private methods
    }
    UserBase <|-- UserTimer
    class TaskQueue {
        <<class>>
        +CJC_ASSERT()
        +CreateThreads()
        +CreateThreads()
        +WaitForAllTasksCompleted()
        -2 private methods
    }
    class UserMemoryUsage {
        +UserMemoryUsage()
        +OutputResult()
        +Start()
        +Stop()
        -2 private methods
    }
    UserBase <|-- UserMemoryUsage
    class TriggerPointSetter {
        +SetICETriggerPoint()
        +SetICETriggerPoint()
        +SetICETriggerPoint()
        -2 private methods
    }
    class ParallelUtil {
        +taskQueue()
        +chirTypeCache()
        +funcForTranlateASTNode()
        -1 private methods
    }
    class PData {
        +Commit()
        +ResetSoft()
        +CommitScope()
        +CommitScope()
    }
    class UserCodeInfo {
        +UserCodeInfo()
        +OutputResult()
        +RecordInfo()
        -1 private methods
    }
    UserBase <|-- UserCodeInfo
    class UnicodeCharSet {
        <<struct>>
        -2 private methods
    }
    class Recompositions {
        -2 private methods
    }
    class NullPointerException {
        +NullPointerException()
    }
    class Task {
        +fn()
    }
    class Out64 {
        -1 private methods
    }
    class Info {
        -1 private methods
    }
    class UnicodeCharRange {
        <<struct>>
    }
```

## 源文件

共 28 个文件。主要文件：

- `src/Utils/FileUtil.cpp` (0 classes, 70 functions)
- `include/cangjie/Utils/Utils.h` (2 classes, 17 functions)
- `src/Utils/UnicodeNFC.cpp` (4 classes, 11 functions)
- `src/Utils/Unicode.cpp` (0 classes, 21 functions)
- `include/cangjie/Utils/SafePointer.h` (1 classes, 10 functions)
- `include/cangjie/Utils/Unicode.h` (4 classes, 0 functions)
- `src/Utils/Utils.cpp` (0 classes, 12 functions)
- `include/cangjie/Utils/PartiallyPersistent.h` (3 classes, 0 functions)
- `src/Utils/StdUtils/StdUtils.cpp` (0 classes, 8 functions)
- `include/cangjie/Utils/TaskQueue.h` (2 classes, 0 functions)
- `src/Utils/SignalWin.cpp` (0 classes, 6 functions)
- `src/Utils/UserMemoryUsage.h` (2 classes, 0 functions)
- `src/Utils/UserTimer.h` (2 classes, 0 functions)
- `include/cangjie/Utils/CastingTemplate.h` (0 classes, 5 functions)
- `src/Utils/SignalUnix.cpp` (0 classes, 5 functions)
- `src/Utils/UnicodeWidth.cpp` (0 classes, 5 functions)
- `src/Utils/ICEUtil.cpp` (0 classes, 4 functions)
- `src/Utils/SignalUtil.cpp` (0 classes, 4 functions)
- `include/cangjie/Utils/FileUtil.h` (1 classes, 0 functions)
- `include/cangjie/Utils/ICEUtil.h` (1 classes, 0 functions)
