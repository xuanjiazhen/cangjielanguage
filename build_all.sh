#!/bin/bash
#=============================================================================
# Cangjie SDK Unified Build Script
# Builds the complete Cangjie SDK from the consolidated cangjielanguage repo.
#
# Usage:
#   ./build_all.sh [--build-type release|debug|relwithdebinfo] [--clean] [--no-tools]
#
# Examples:
#   ./build_all.sh                           # release build, full SDK
#   ./build_all.sh --build-type debug        # debug build
#   ./build_all.sh --clean                   # clean then release build
#   ./build_all.sh --no-tools                # skip toolchain tools build
#=============================================================================

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD_TYPE="release"
DO_CLEAN=false
BUILD_TOOLS=true
SDK_VERSION=""
CANGJIE_VERSION="${CANGJIE_VERSION:-1.1.0}"
OPENSSL_PATH="${OPENSSL_PATH:-}"
CJDB_BUILD=true
SKIP_TESTS=true
JOBS="${JOBS:-$(nproc)}"
NATIVE_DIR=""

# Parse arguments
for arg in "$@"; do
    case "$arg" in
        --build-type) BUILD_TYPE="$2"; shift 2;;
        --build-type=*) BUILD_TYPE="${arg#*=}"; shift;;
        --clean) DO_CLEAN=true; shift;;
        --no-tools) BUILD_TOOLS=false; shift;;
        --with-tests) SKIP_TESTS=false; shift;;
        --sdk-version) SDK_VERSION="$2"; shift 2;;
        --sdk-version=*) SDK_VERSION="${arg#*=}"; shift;;
        --cangjie-version) CANGJIE_VERSION="$2"; shift 2;;
        --cangjie-version=*) CANGJIE_VERSION="${arg#*=}"; shift;;
        --openssl-path) OPENSSL_PATH="$2"; shift 2;;
        --openssl-path=*) OPENSSL_PATH="${arg#*=}"; shift;;
        --jobs) JOBS="$2"; shift 2;;
        --jobs=*) JOBS="${arg#*=}"; shift;;
        --no-cjdb) CJDB_BUILD=false; shift;;
        -h|--help)
            echo "Usage: $0 [options]"
            echo ""
            echo "Options:"
            echo "  --build-type TYPE    Build type: release (default), debug, relwithdebinfo"
            echo "  --clean              Clean all build artifacts before building"
            echo "  --no-tools           Skip building toolchain tools (cjpm, cjfmt, hle, LSP)"
            echo "  --with-tests         Build and run tests"
            echo "  --sdk-version VER    SDK version string"
            echo "  --cangjie-version V  Cangjie language version (default: 1.1.0)"
            echo "  --openssl-path PATH  Path to OpenSSL libraries"
            echo "  --jobs N             Number of parallel jobs (default: nproc)"
            echo "  --no-cjdb            Skip building the debugger (cjdb)"
            exit 0
            ;;
        *) echo "Unknown option: $arg"; exit 1;;
    esac
done

# Determine native build platform
NATIVE_DIR="linux_$(uname -m)_cjnative"
OPENSSL_ARG=""
if [ -n "$OPENSSL_PATH" ]; then
    OPENSSL_ARG="--target-lib=$OPENSSL_PATH"
fi

echo "============================================"
echo "  Cangjie SDK Unified Build"
echo "  Root:     $ROOT_DIR"
echo "  Type:     $BUILD_TYPE"
echo "  Version:  $CANGJIE_VERSION"
echo "  Jobs:     $JOBS"
echo "============================================"

#=====================================================================
# Step 1: Cangjie Compiler + Debugger (cjdb)
#=====================================================================
echo ""
echo ">>> Step 1: Building Cangjie Compiler & Debugger"

cd "$ROOT_DIR/compiler"

if $DO_CLEAN; then
    python3 build.py clean
fi

BUILD_OPTS="-t $BUILD_TYPE"
if $CJDB_BUILD; then
    BUILD_OPTS="$BUILD_OPTS --build-cjdb"
fi
if $SKIP_TESTS; then
    BUILD_OPTS="$BUILD_OPTS --no-tests"
fi
if [ -n "$OPENSSL_PATH" ]; then
    BUILD_OPTS="$BUILD_OPTS --target-lib=$OPENSSL_PATH"
fi

python3 build.py build $BUILD_OPTS
python3 build.py install

# Verify compiler installation
source output/envsetup.sh
cjc -v

echo ">>> Step 1 Complete: Compiler built successfully"

#=====================================================================
# Step 2: Cangjie Runtime
#=====================================================================
echo ""
echo ">>> Step 2: Building Cangjie Runtime"

cd "$ROOT_DIR/runtime"

if $DO_CLEAN; then
    python3 build.py clean
fi

python3 build.py build -t release -v "$CANGJIE_VERSION"
python3 build.py install

# Copy runtime output to compiler output for SDK assembly
cp -rf "$ROOT_DIR/runtime/output/common/linux_release_$(uname -m)/lib" \
       "$ROOT_DIR/compiler/output/" 2>/dev/null || \
cp -rf "$ROOT_DIR/runtime/output/common/linux_${BUILD_TYPE}_$(uname -m)/lib" \
       "$ROOT_DIR/compiler/output/" 2>/dev/null || true
cp -rf "$ROOT_DIR/runtime/output/common/linux_release_$(uname -m)/runtime" \
       "$ROOT_DIR/compiler/output/" 2>/dev/null || \
cp -rf "$ROOT_DIR/runtime/output/common/linux_${BUILD_TYPE}_$(uname -m)/runtime" \
       "$ROOT_DIR/compiler/output/" 2>/dev/null || true

echo ">>> Step 2 Complete: Runtime built successfully"

#=====================================================================
# Step 3: Cangjie Standard Library
#=====================================================================
echo ""
echo ">>> Step 3: Building Cangjie Standard Library"

cd "$ROOT_DIR/stdlib"

if $DO_CLEAN; then
    python3 build.py clean
fi

STDLIB_BUILD_OPTS="-t $BUILD_TYPE --target-lib=$ROOT_DIR/runtime/output"
if [ -n "$OPENSSL_PATH" ]; then
    STDLIB_BUILD_OPTS="$STDLIB_BUILD_OPTS --target-lib=$OPENSSL_PATH"
fi

python3 build.py build $STDLIB_BUILD_OPTS
python3 build.py install

# Copy stdlib output to compiler output for SDK assembly
cp -rf "$ROOT_DIR/stdlib/output/"* "$ROOT_DIR/compiler/output/" 2>/dev/null || true

echo ">>> Step 3 Complete: Standard Library built successfully"

#=====================================================================
# Step 4: STDX Extended Library
#=====================================================================
echo ""
echo ">>> Step 4: Building STDX Extended Library"

cd "$ROOT_DIR/stdx"

if $DO_CLEAN; then
    python3 build.py clean
fi

STDX_BUILD_OPTS="-t $BUILD_TYPE --include=$ROOT_DIR/compiler/include"
if [ -n "$OPENSSL_PATH" ]; then
    STDX_BUILD_OPTS="$STDX_BUILD_OPTS --target-lib=$OPENSSL_PATH"
fi

python3 build.py build $STDX_BUILD_OPTS
python3 build.py install

export CANGJIE_STDX_PATH="$ROOT_DIR/stdx/target/$NATIVE_DIR/static/stdx"

echo ">>> Step 4 Complete: STDX built successfully"

#=====================================================================
# Step 5: Toolchain Tools (optional)
#=====================================================================
if $BUILD_TOOLS; then
    echo ""
    echo ">>> Step 5: Building Toolchain Tools"

    # cjpm
    echo "  -> Building cjpm..."
    cd "$ROOT_DIR/tools/cjpm/build"
    if $DO_CLEAN; then
        python3 build.py clean
    fi
    python3 build.py build -t $BUILD_TYPE --set-rpath \$ORIGIN/../../runtime/lib/$NATIVE_DIR
    python3 build.py install

    # cjfmt
    echo "  -> Building cjfmt..."
    cd "$ROOT_DIR/tools/cjfmt/build"
    if $DO_CLEAN; then
        python3 build.py clean
    fi
    python3 build.py build -t $BUILD_TYPE
    python3 build.py install

    # hle (HyperLang Extension)
    echo "  -> Building hle..."
    cd "$ROOT_DIR/tools/hyperlangExtension/build"
    if $DO_CLEAN; then
        python3 build.py clean
    fi
    python3 build.py build -t $BUILD_TYPE
    python3 build.py install

    # LSP Server
    echo "  -> Building LSP Server..."
    cd "$ROOT_DIR/tools/cangjie-language-server/build"
    if $DO_CLEAN; then
        python3 build.py clean
    fi
    python3 build.py build -t $BUILD_TYPE -j "$JOBS"
    python3 build.py install

    echo ">>> Step 5 Complete: Tools built successfully"
else
    echo ""
    echo ">>> Step 5: Skipped (--no-tools)"
fi

#=====================================================================
# Step 6: Package SDK
#=====================================================================
echo ""
echo ">>> Step 6: Packaging SDK"

mkdir -p "$ROOT_DIR/software"
rm -rf "$ROOT_DIR/software/"*

# Copy main SDK (compiler + runtime + stdlib)
cp -R "$ROOT_DIR/compiler/output" "$ROOT_DIR/software/cangjie"

# Remove ast-support.a (not needed in distribution)
rm -f "$ROOT_DIR/software/cangjie/lib/$NATIVE_DIR/libcangjie-ast-support.a"

# Copy tools into SDK
if $BUILD_TOOLS; then
    mkdir -p "$ROOT_DIR/software/cangjie/tools/bin"
    mkdir -p "$ROOT_DIR/software/cangjie/tools/config"

    cp "$ROOT_DIR/tools/cjpm/dist/cjpm" "$ROOT_DIR/software/cangjie/tools/bin/" 2>/dev/null || true
    cp "$ROOT_DIR/tools/cjfmt/build/build/bin/cjfmt" "$ROOT_DIR/software/cangjie/tools/bin/" 2>/dev/null || true
    cp "$ROOT_DIR/tools/cjfmt/config/"*.toml "$ROOT_DIR/software/cangjie/tools/config/" 2>/dev/null || true
    cp "$ROOT_DIR/tools/hyperlangExtension/target/bin/main" "$ROOT_DIR/software/cangjie/tools/bin/hle" 2>/dev/null || true
    cp -r "$ROOT_DIR/tools/hyperlangExtension/src/dtsparser" "$ROOT_DIR/software/cangjie/tools/" 2>/dev/null || true
    cp "$ROOT_DIR/tools/cangjie-language-server/output/bin/LSPServer" "$ROOT_DIR/software/cangjie/tools/bin/" 2>/dev/null || true
fi

# Set permissions and create archive
chmod -R 750 "$ROOT_DIR/software/cangjie"
cd "$ROOT_DIR/software"
SDK_NAME="linux-$(uname -m)"
tar --format=gnu -zcvf "cangjie-sdk-${SDK_NAME}-${CANGJIE_VERSION}.tar.gz" cangjie
chmod 550 "cangjie-sdk-${SDK_NAME}-${CANGJIE_VERSION}.tar.gz"

# Package STDX separately
if [ -d "$ROOT_DIR/stdx/target/$NATIVE_DIR" ]; then
    cp -r "$ROOT_DIR/stdx/target/$NATIVE_DIR" "$ROOT_DIR/software/"
    chmod -R 750 "$ROOT_DIR/software/$NATIVE_DIR"
    cd "$ROOT_DIR/software"
    zip -qr "cangjie-stdx-${SDK_NAME}-${CANGJIE_VERSION}.zip" "$NATIVE_DIR"
    chmod 550 "cangjie-stdx-${SDK_NAME}-${CANGJIE_VERSION}.zip"
fi

echo ">>> Step 6 Complete: SDK packaged in software/"

#=====================================================================
# Step 7: Verify Hello Cangjie
#=====================================================================
echo ""
echo ">>> Step 7: Verifying with Hello Cangjie"

cd "$ROOT_DIR"
source "$ROOT_DIR/software/cangjie/envsetup.sh"

echo 'main() { println("Hello, Cangjie") }' > /tmp/hello_test.cj
cjc /tmp/hello_test.cj -o /tmp/hello_test && /tmp/hello_test
rm -f /tmp/hello_test.cj /tmp/hello_test

echo ""
echo "============================================"
echo "  SDK Build Complete!"
echo "  Output: $ROOT_DIR/software/"
echo "============================================"
ls -lh "$ROOT_DIR/software/"*.tar.gz "$ROOT_DIR/software/"*.zip 2>/dev/null || ls -lh "$ROOT_DIR/software/"

cd "$ROOT_DIR"
