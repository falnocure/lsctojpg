# 🖼️ LSC to DDS/JPG Converter Pro

> **Professional Edition** - Enhanced version of [lsc2dds-py](https://github.com/Trisnox/lsc2dds-py) with modern GUI and standalone executable!

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.8+-blue)

## ✨ Features

- 🚀 **Standalone Executable** - No Python installation required!
- 🎨 **Professional GUI** - Modern, polished interface with dark theme
- 📁 **Drag & Drop** - Easy file/folder selection
- 🔄 **Auto Pipeline** - LSC → DDS → JPG (fully automatic)
- 📦 **Batch Conversion** - Convert entire folders at once
- 👁️ **Live Preview** - See textures before converting
- ⚙️ **Flexible Options** - JPG, DDS, or Both formats
- 📊 **Real-time Stats** - Progress tracking and file statistics
- 🎯 **Quality Control** - Adjustable JPG quality (50-100%)

## 📸 Screenshots

### Professional GUI
```
┌─────────────────────────────────────────────────────────────────────┐
│  🎨 LSC Converter Pro           ❓ Help    ℹ️ About                 │
│  Convert Lost Saga LSC textures to JPG/DDS instantly                │
├──────────────────────────────────┬──────────────────────────────────┤
│ 📁 File Selection                │ 👁️ Preview                      │
│                                  │                                  │
│ Input:  [____________] [Browse]  │  ┌────────────────────────────┐ │
│ Output: [____________] [Browse]  │  │                            │ │
│                                  │  │     Image Preview          │ │
│ ⚙️ Conversion Options            │  │                            │ │
│                                  │  └────────────────────────────┘ │
│ Output Format:                   │                                  │
│  📷 JPG  🎮 DDS  📦 Both         │ 📊 Statistics                    │
│                                  │                                  │
│ JPG Quality: [━━━━●━━━━] 95%    │ Total:      Converted:   Size:   │
│                                  │ 0 files     0 files     0 MB    │
│ 📄 Files to Convert (24 files)   │                                  │
│ ┌────────────────────────────┐  │                                  │
│ │ 📄 63222_1.lsc    👁️       │  │                                  │
│ │ 📄 63254_1.lsc    👁️       │  │                                  │
│ │ ...                        │  │                                  │
│ └────────────────────────────┘  │                                  │
├──────────────────────────────────┴──────────────────────────────────┤
│ Progress: [━━━━━━━━━━━━━━━━━━━━━━━━━━] 100%                        │
│ ✅ Completed! 48 files (15.2 MB)            🚀 Start Conversion     │
└─────────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Option 1: Download Executable (Recommended) ⭐

**No Python required!** Just download and run!

```bash
# Download the pre-built executable (Linux)
# Available in releases section or build yourself

# Run the executable
./LSCConverterPro
```

### Option 2: Build from Source

1. **Clone repository**
   ```bash
   git clone https://github.com/Trisnox/lsc2dds-py.git
   cd lsc2dds-py
   ```

2. **Build executable**
   ```bash
   chmod +x build.sh
   ./build.sh
   ```

3. **Run the executable**
   ```bash
   ./dist/LSCConverterPro
   ```

### Option 3: Run with Python

1. **Install dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Run GUI**
   ```bash
   python main.py
   ```

3. **Or use helper scripts**
   ```bash
   ./run_gui.sh    # Launch GUI
   ./run_cli.sh    # Launch CLI
   ```

### Usage

#### 🖥️ GUI Mode (Recommended)

**Option 1: Using run script (auto-setup venv)**
```bash
./run_gui.sh
```

**Option 2: Manual**
```bash
source venv/bin/activate
python main.py
```

Then:
1. Click **Browse** to select your LSC file or folder
2. Choose output format (JPG, DDS, or Both)
3. Adjust quality if needed
4. Click **Convert** 🚀

#### 💻 CLI Mode

**Option 1: Using run script (auto-setup venv)**
```bash
./run_cli.sh texture.lsc
```

**Option 2: Manual**
```bash
source venv/bin/activate

# Convert single file to JPG
python cli.py texture.lsc

# Convert to DDS only
python cli.py texture.lsc -f dds

# Convert to both formats
python cli.py texture.lsc -f both

# Convert entire folder
python cli.py ./textures/ -o ./output/

# With custom quality
python cli.py texture.lsc -q 90

# Verbose output
python cli.py ./textures/ -v
```

**CLI Options:**
```
  input               Input LSC file or folder
  -o, --output        Output directory (default: same as input)
  -f, --format        Output format: jpg, dds, or both (default: jpg)
  -q, --quality       JPG quality 50-100 (default: 95)
  -v, --verbose       Show detailed output
```

## 📁 Project Structure

```
lsc2dds-py/
├── main.py              # GUI entry point
├── cli.py               # CLI entry point
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── src/
│   ├── __init__.py
│   ├── gui/
│   │   ├── __init__.py
│   │   └── main_gui.py      # Modern GUI implementation
│   └── utils/
│       ├── __init__.py
│       └── converter.py     # Core conversion logic
└── output/             # Default output directory
```

## 🔧 How It Works

The conversion pipeline:

```
LSC File → [Byte Transformation] → DDS Format → [PIL Image] → JPG File
```

1. **LSC → DDS**: Applies byte-level transformation (original algorithm)
2. **DDS → JPG**: Uses Pillow to decode DDS and save as JPG

The process is **automatic** - you don't need to manually convert to DDS first!

## 🛠️ Building Executable

### Quick Build (Linux)

```bash
# Run build script
./build.sh

# Executable will be in dist/
./dist/LSCConverterPro
```

### Manual Build

```bash
# Install PyInstaller
pip install pyinstaller

# Build with custom options
pyinstaller \
    --name "LSCConverterPro" \
    --onefile \
    --windowed \
    --add-data "src:src" \
    --hidden-import customtkinter \
    --hidden-import PIL \
    main.py
```

### Build for Windows (Cross-compile)

```bash
# Install wine and python for Windows
pip install pyinstaller

# Build Windows executable
pyinstaller --onefile --windowed --name "LSCConverterPro.exe" main.py
```

### Build for macOS

```bash
# On macOS
pyinstaller --onefile --windowed --name "LSCConverterPro.app" main.py
```

**Build Output:**
- `dist/LSCConverterPro` - Linux executable (~20 MB)
- `dist/LSCConverterPro.exe` - Windows executable (~25 MB)
- `dist/LSCConverterPro.app` - macOS application bundle

## 📋 Requirements

**For running from source:**
- Python 3.8 or higher
- `customtkinter` - Modern GUI framework
- `Pillow` - Image processing
- `tkinter` - GUI toolkit (usually pre-installed)

**For building executable:**
- PyInstaller 6.0+

## 🆚 Comparison: Original vs Enhanced

| Feature | Original | Enhanced (Pro) |
|---------|----------|----------------|
| GUI | ❌ CLI only | ✅ Professional GUI |
| Standalone Executable | ❌ | ✅ Yes (~20MB) |
| Output Format | DDS only | JPG, DDS, or Both |
| Preview | ❌ | ✅ Live preview with stats |
| Progress Bar | ❌ | ✅ Real-time with % |
| Batch Convert | ✅ Basic | ✅ Advanced + file list |
| Quality Control | ❌ | ✅ Adjustable (50-100%) |
| Pipeline | LSC → DDS | LSC → DDS → JPG (auto) |
| Drag & Drop | ✅ Basic | ✅ Enhanced UI |
| Statistics | ❌ | ✅ File count, size |
| Help/About | ❌ | ✅ Built-in dialogs |

## 🐛 Troubleshooting

**Issue**: Preview doesn't show
- **Solution**: Make sure the LSC file is valid. Some files might be corrupted.

**Issue**: Conversion fails
- **Solution**: Check if the input file has `.lsc` extension and is a valid Lost Saga texture file.

**Issue**: GUI looks weird
- **Solution**: Update dependencies: `pip install -r requirements.txt --upgrade`

## 📄 License

MIT License - Same as original project

## 🙏 Credits

- **Original Creator**: [Trisnox](https://github.com/Trisnox/lsc2dds-py)
- **Enhanced By**: Community improvements
- **GUI Framework**: [customtkinter](https://github.com/TomSchimansky/CustomTkinter)
- **Image Processing**: [Pillow](https://python-pillow.org/)

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

---

**Happy Converting! 🎉**
