#!/bin/bash
# Simple build script for LSC Converter Pro
# Creates standalone executable

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "========================================"
echo "🔨 Building LSC Converter Pro"
echo "========================================"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install/upgrade dependencies
echo "📦 Installing dependencies..."
pip install --upgrade pip -q
pip install -r requirements.txt -q
pip install pyinstaller -q

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf build dist

# Build with PyInstaller
echo "🚀 Building executable..."
pyinstaller \
    --name "LSCConverterPro" \
    --onefile \
    --windowed \
    --add-data "src:src" \
    --hidden-import customtkinter \
    --hidden-import PIL \
    --hidden-import PIL.Image \
    --hidden-import PIL.ImageTk \
    main.py

echo ""
echo "========================================"
echo "✅ Build Complete!"
echo "========================================"
echo ""
echo "📦 Executable location:"
ls -lh dist/
echo ""
echo "💡 To run:"
echo "   ./dist/LSCConverterPro"
echo ""
