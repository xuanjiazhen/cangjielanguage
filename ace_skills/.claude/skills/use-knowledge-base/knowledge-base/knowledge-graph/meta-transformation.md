# MetaTransformation (元变换) — 类关系图

```mermaid
classDiagram
    class MetaTransformPluginBuilder {
        +BuildCHIRPluginManager()
    }
    class MetaTransformPluginInfo {
        <<struct>>
        -1 private methods
    }
```

## 源文件

共 1 个文件。主要文件：

- `include/cangjie/MetaTransformation/MetaTransform.h` (4 classes, 2 functions)
