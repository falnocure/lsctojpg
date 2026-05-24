# 🚀 Quick Start Guide - LSC Converter Pro

## Cara Tercepat (Recommended)

### 1. Pakai Executable (No Python!)

```bash
# Langsung jalankan executable
./dist/LSCConverterPro
```

**Done!** Gak perlu install apapun! 🎉

---

## Cara Lain

### 2. Build Sendiri Executable-nya

```bash
# Clone repo
git clone https://github.com/Trisnox/lsc2dds-py.git
cd lsc2dds-py

# Build executable
chmod +x build.sh
./build.sh

# Jalankan
./dist/LSCConverterPro
```

### 3. Run dengan Python

```bash
# Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Jalankan GUI
python main.py

# Atau pakai script
./run_gui.sh
```

---

## Cara Pakai Aplikasi

### Convert 1 File

1. Buka aplikasi
2. Klik **Browse** di Input
3. Pilih file `.lsc`
4. Pilih format output (JPG/DDS/Both)
5. Klik **Start Conversion**

### Convert 1 Folder (Batch)

1. Buka aplikasi
2. Klik **Browse** di Input
3. Pilih folder yang berisi file `.lsc`
4. Pilih format output
5. Klik **Start Conversion**

### CLI Mode (Terminal)

```bash
# Convert 1 file
./run_cli.sh texture.lsc

# Convert folder
./run_cli.sh texture/ -o output/ -f both -v

# Lihat bantuan
./run_cli.sh --help
```

---

## Tips

- ✅ **Format "Both"**: Buat backup DDS + convert ke JPG
- ✅ **Quality 95%**: Default yang bagus untuk JPG
- ✅ **Preview**: Klik tombol 👁️ buat lihat texture sebelum convert
- ✅ **Batch**: Bisa convert puluhan file sekaligus!

---

## Troubleshooting

**Aplikasi gak jalan?**
```bash
# Pastikan executable permission
chmod +x dist/LSCConverterPro

# Jalankan lagi
./dist/LSCConverterPro
```

**Error tkinter?**
```bash
# Install tkinter (Ubuntu/Debian)
sudo apt install python3-tk

# Atau rebuild executable
./build.sh
```

---

**Need Help?** Buka aplikasi → klik **❓ Help** button! 😊
