#!/bin/bash
# Generate function-level knowledge base indexes, knowledge graph, and HTML wiki.
#
# Usage:
#   ./generate-all.sh [compiler_dir]
#
# Default compiler_dir: ../cangjie_compiler (relative to repo root)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
REPO_ROOT="$(cd "$SKILL_DIR/../../.." && pwd)"
COMPILER_DIR="${1:-$(cd "$REPO_ROOT/.." && pwd)/cangjie_compiler}"
EXTRACTED_DIR="$SCRIPT_DIR/.extracted"

echo "=== Cangjie Compiler Knowledge Base Generator ==="
echo "Compiler source: $COMPILER_DIR"
echo "Knowledge base:  $SKILL_DIR/knowledge-base"
echo ""

if [ ! -d "$COMPILER_DIR/src" ]; then
    echo "ERROR: Compiler source not found at $COMPILER_DIR/src"
    echo "Usage: $0 /path/to/cangjie_compiler"
    exit 1
fi

echo "[1/4] Extracting C++ symbols..."
python3 "$SCRIPT_DIR/extract-cpp-symbols.py" \
    --source-dir "$COMPILER_DIR" \
    --output-dir "$EXTRACTED_DIR"
echo ""

echo "[2/5] Generating description map..."
python3 "$SCRIPT_DIR/generate-description-map.py" \
    --extracted-dir "$EXTRACTED_DIR"
echo ""

echo "[3/5] Generating function-level indexes (Layer 7 + 8)..."
python3 "$SCRIPT_DIR/generate-function-index.py" \
    --extracted-dir "$EXTRACTED_DIR"
echo ""

echo "[4/5] Generating knowledge graph (Layer 9)..."
python3 "$SCRIPT_DIR/generate-knowledge-graph.py" \
    --extracted-dir "$EXTRACTED_DIR"
echo ""

echo "[5/5] Generating HTML wiki..."
python3 "$SCRIPT_DIR/generate-html-wiki.py" \
    --extracted-dir "$EXTRACTED_DIR" \
    --output-dir "$SKILL_DIR/knowledge-base/html-wiki"
echo ""

echo "=== Done ==="
echo "Generated files:"
find "$SKILL_DIR/knowledge-base/modules/files" -name "*.json" | wc -l | xargs -I{} echo "  Layer 7+8: {} JSON files"
find "$SKILL_DIR/knowledge-base/knowledge-graph" -type f | wc -l | xargs -I{} echo "  Layer 9:   {} graph files"
find "$SKILL_DIR/knowledge-base/html-wiki" -name "*.html" | wc -l | xargs -I{} echo "  HTML wiki: {} pages"
echo ""
echo "Open knowledge-base/html-wiki/index.html in a browser to view the wiki."
