# ConditionalCompilation (条件编译) — 类关系图

```mermaid
classDiagram
    class ConditionalCompilationImpl {
        +ConditionalCompilationImpl()
        +HandleConditionalCompilation()
        +HandleFileConditionalCompilation()
        -14 private methods
    }
    class ConditionalCompilation {
        +ConditionalCompilation()
        +~ConditionalCompilation()
        +HandleConditionalCompilation()
        +HandleFileConditionalCompilation()
    }
```

## 源文件

共 3 个文件。主要文件：

- `include/cangjie/ConditionalCompilation/ConditionalCompilation.h` (1 classes, 0 functions)
- `src/ConditionalCompilation/ConditionalCompilationImpl.h` (1 classes, 0 functions)
- `src/ConditionalCompilation/ConditionalCompilation.cpp` (0 classes, 1 functions)
