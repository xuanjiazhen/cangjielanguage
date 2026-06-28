# Exception Frame PCs Task Log

## Status

- Runtime-side changes are present in the workspace.
- No restore patch was needed for the exception frame PC work itself.
- This log records the code structure and exact anchors for follow-up work by other agents.

## Primary Goal

Expose a runtime API that returns the current managed stack's frame PC array during exception initialization, so upper layers can store raw PCs on the exception object.

## Code Structure And Anchors

### Exception state carrier

- `ExceptionWrapper::GetLiteFrameInfos()` at `runtime/src/Exception/Exception.h:159`
- `ExceptionWrapper::GetFramePCs()` at `runtime/src/Exception/Exception.h:161`
- `ExceptionWrapper::framePCs` storage at `runtime/src/Exception/Exception.h:236`

Meaning:

- `liteFrameInfos` is still the internal runtime stack metadata buffer.
- `framePCs` is the new cached, one-PC-per-managed-frame array for upper-layer consumption.

### Runtime collection path

- `FRAME_INFO_ELEMENT_SIZE = 3` at `runtime/src/CompilerCalls.cpp:494`
- `RecordCurrentExceptionFrames(ExceptionWrapper&)` at `runtime/src/CompilerCalls.cpp:496`
- `BuildInt64Array(...)` at `runtime/src/CompilerCalls.cpp:534`

Meaning:

- Each managed frame in `liteFrameInfos` is encoded as a triple.
- `RecordCurrentExceptionFrames` reuses the existing stack collection path, preserves SOF trimming logic, and extracts every frame's first element as the frame PC.
- `BuildInt64Array` is the shared helper that materializes `Array<Int64>` return values for runtime APIs.

### Existing stack trace API

- `MCC_FillInStackTraceImpl(...)` declaration at `runtime/src/CompilerCalls.h:93`
- `MCC_FillInStackTraceImpl(...)` implementation at `runtime/src/CompilerCalls.cpp:551`

Meaning:

- This remains the existing exception stack initialization API.
- It now also goes through `RecordCurrentExceptionFrames`, so both `liteFrameInfos` and `framePCs` are refreshed from the same collection helper.

### New frame PC API

- `MCC_FillInExceptionFramePCsImpl(...)` declaration at `runtime/src/CompilerCalls.h:94`
- `MCC_FillInExceptionFramePCsImpl(...)` implementation at `runtime/src/CompilerCalls.cpp:588`
- Return path using cached frame PCs at `runtime/src/CompilerCalls.cpp:601`

Meaning:

- This API returns `Array<Int64>` containing one raw frame PC per managed frame.
- It is intended to be called from exception object initialization code in upper layers.

### Exported aliases

- ELF/common alias in `runtime/src/CommonAlias.h:68`
- macOS declaration in `runtime/src/MacAlias.h:89`
- macOS symbol alias in `runtime/src/MacAlias.h:90`

Exported symbol name:

- `CJ_MCC_FillInExceptionFramePCsImpl`

### Human-facing integration note

- Goal section at `runtime/exception_frame_pcs_zh.md:3`
- Current behavior section at `runtime/exception_frame_pcs_zh.md:11`
- Change summary section at `runtime/exception_frame_pcs_zh.md:26`
- Recommended integration point at `runtime/exception_frame_pcs_zh.md:78`
- Current limitation section at `runtime/exception_frame_pcs_zh.md:92`
- Follow-up section at `runtime/exception_frame_pcs_zh.md:101`

## What The Runtime Does Now

1. Collects managed stack frames through the existing `StackManager::RecordLiteFrameInfos(...)` path.
2. Preserves the existing SOF trimming behavior.
3. Extracts frame PCs from `liteFrameInfos` using a step of 3.
4. Stores those PCs in `ExceptionWrapper::framePCs`.
5. Exposes them through `MCC_FillInExceptionFramePCsImpl` and `CJ_MCC_FillInExceptionFramePCsImpl`.

## What Is Still Left For Upper Layers

1. Add an `Array<Int64>` field on the standard-library or compiler-side exception object if raw PCs must be retained on the object.
2. Call `CJ_MCC_FillInExceptionFramePCsImpl(...)` during exception initialization.
3. Optionally decide whether the upper layer should call both stack APIs or only the raw-PC API.

## Validation Notes

- File-level diagnostics for the touched runtime file were clean after the last local fix.
- The focused incremental runtime build no longer reported the temporary `CompilerCalls.cpp` unused-variable failure.
- Remaining build failure in the container was the pre-existing shared `CJThreadGetState` error from `Mutator.h`, not introduced by this work.

## Handoff Guidance

- If another agent needs to continue implementation, start from `runtime/src/CompilerCalls.cpp:588` and `runtime/src/Exception/Exception.h:161`.
- If another agent needs to wire the language side, start from the exception object initialization path and call `CJ_MCC_FillInExceptionFramePCsImpl` there.