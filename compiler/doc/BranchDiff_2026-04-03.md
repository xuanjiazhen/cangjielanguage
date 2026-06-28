# Branch Difference Archive (2026-04-03)

## Scope

- Repository: `cangjie_compiler`
- Compared branches: `origin/main` -> `origin/dev`
- Archive date: `2026-04-03`

## Baseline Revisions

- `origin/main`: `90a739d52c56b7787acedd5af2c7c7d9d08d9c42`
- `origin/dev`: `08f93c56356b0548358bc0b18b4bd43608f6f66b`

## High-Level Summary

- Divergence (`origin/main...origin/dev`): `658 1006`
  - Left (`main` unique): `658`
  - Right (`dev` unique): `1006`
- Code delta (`origin/main..origin/dev`):
  - `558 files changed`
  - `13221 insertions(+)`
  - `20528 deletions(-)`

## Hotspot Directories (by changed file count)

1. `src` : `372`
2. `include` : `122`
3. `unittests` : `34`
4. `third_party` : `7`
5. `(root)` : `6`

## Top Churn Files (main..dev)

1. `third_party/llvmPatch.diff` : `13690` (`+1092/-12598`)
2. `src/Parse/AttachComment.cpp` : `1492` (`+1393/-99`)
3. `src/CHIR/IR/Value/Value.cpp` : `564` (`+201/-363`)
4. `src/Sema/NativeFFI/ObjC/AfterTypeCheck/Interop/RewriteObjCTypechecks.cpp` : `538` (`+538/-0`)
5. `unittests/Parse/ParseCommentTest.cpp` : `530` (`+521/-9`)

## Adversarial Review Notes (3 rounds)

- Round 1: found inconsistent figures caused by mixed comparison scopes (`local` vs `origin`).
- Round 2: scope conflict explicitly checked; remote branch scope selected as the only valid answer for "latest dev/main".
- Round 3: final adjudication accepted terminal-verified remote metrics as publishable output.

## Reproducibility Commands

```bash
git fetch --all --prune
git rev-parse origin/main origin/dev
git rev-list --left-right --count origin/main...origin/dev
git diff --shortstat origin/main..origin/dev
git diff --name-only origin/main..origin/dev \
  | awk -F/ '{if (NF==1) d="(root)"; else d=$1} {c[d]++} END {for (k in c) printf "%d %s\n", c[k], k}' \
  | sort -nr | head -n 10
git diff --numstat origin/main..origin/dev \
  | awk '{a=$1;d=$2;if(a=="-")a=0;if(d=="-")d=0;print a+d"\t"a"\t"d"\t"$3}' \
  | sort -nr | head -n 10
```

## Notes

- This archive records remote tracking branches (`origin/*`) as the source of truth.
- If branch heads move, rerun the reproducibility commands and update this file.