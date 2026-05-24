# 🚀 Cara Menjalankan LSC Converter Pro

## ⚡ Quick Launch

### Metode 1: Pakai Executable (Recommended)

```bash
cd /mnt/data_nas/project-bot/convert-lsc-to-jpg
./dist/LSCConverterPro
```

**Note**: Butuh display/GUI (X11). Kalau via SSH, pakai X11 forwarding:
```bash
ssh -X user@server
./dist/LSCConverterPro
```

### Metode 2: Pakai Python Script

```bash
cd /mnt/data_nas/project-bot/convert-lsc-to-jpg

# Activate virtual environment
source venv/bin/activate

# Run GUI
python main.py

# Atau langsung
./run_gui.sh
```

### Metode 3: CLI Mode (Tanpa GUI)

```bash
cd /mnt/data_nas/project-bot/convert-lsc-to-jpg

# Convert 1 file
./run_cli.sh texture/63222_1.lsc

# Convert folder ke JPG
./run_cli.sh texture/ -f jpg

# Convert folder ke JPG + DDS
./run_cli.sh texture/ -o output/ -f both -v
```

---

## 📋 Langkah-langkah Lengkap

### 1. Pertama Kali Setup

```bash
# Masuk folder
cd /mnt/data_nas/project-bot/convert-lsc-to-jpg

# Buat virtual environment (jika belum ada)
python3 -m venv venv

# Install dependencies
source venv/bin/activate
pip install -r requirements.txt

# Build executable
./build.sh
```

### 2. Jalankan Aplikasi

**Dengan Display/GUI:**
```bash
./dist/LSCConverterPro
```

**Tanpa Display (CLI only):**
```bash
./run_cli.sh texture/ -f both -v
```

---

## 🎮 Cara Pakai GUI

1. **Buka Aplikasi**
   ```bash
   ./dist/LSCConverterPro
   ```

2. **Pilih Folder LSC**
   - Klik tombol **"📂 Browse Folder"** di "LSC Folder"
   - Pilih folder yang berisi file `.lsc`
   - Aplikasi akan scan dan tampilkan jumlah file

3. **Pilih Folder Output (Optional)**
   - Klik **"📁 Choose Output"** jika mau output ke folder lain
   - Kosongkan jika mau output sama dengan input

4. **Pilih Format**
   - 📷 **JPG Only**: Hanya convert ke JPG
   - 🎮 **DDS Only**: Hanya convert ke DDS
   - 📦 **Both**: Convert ke JPG + DDS sekaligus

5. **Atur Quality (untuk JPG)**
   - Geser slider quality (50-100%)
   - Default 95% sudah bagus

6. **Preview File (Optional)**
   - Klik file di list "Files Found"
   - Klik tombol **"👁️ Preview"** untuk lihat gambar

7. **Start Conversion**
   - Klik **"🚀 Start Conversion"**
   - Tunggu progress bar selesai
   - Done! File ada di folder output

---

## 🖥️ Cara Pakai CLI

### Convert Single File
```bash
./run_cli.sh texture/63222_1.lsc
# Output: texture/63222_1.jpg
```

### Convert Folder
```bash
./run_cli.sh texture/
# Output: texture/*.jpg (semua file)
```

### Convert dengan Output Folder
```bash
./run_cli.sh texture/ -o output/
# Output: output/*.jpg
```

### Convert ke JPG + DDS
```bash
./run_cli.sh texture/ -f both
# Output: texture/*.jpg dan texture/*.dds
```

### Verbose Mode (lihat progress)
```bash
./run_cli.sh texture/ -f both -v
# Output: Lihat progress satu per satu
```

### Lihat Bantuan
```bash
./run_cli.sh --help
```

---

## 🐛 Troubleshooting

### Error: "no display name and no $DISPLAY"

**Solusi 1**: Pakai X11 Forwarding (via SSH)
```bash
ssh -X user@server
./dist/LSCConverterPro
```

**Solusi 2**: Pakai CLI mode (tanpa GUI)
```bash
./run_cli.sh texture/ -f both
```

**Solusi 3**: Set DISPLAY variable
```bash
export DISPLAY=:0
./dist/LSCConverterPro
```

### Error: "Permission denied"

```bash
chmod +x dist/LSCConverterPro
chmod +x run_gui.sh
chmod +x run_cli.sh
```

### Error: "ModuleNotFoundError"

```bash
source venv/bin/activate
pip install -r requirements.txt
./build.sh
```

### Executable tidak bisa dibuka

Rebuild executable:
```bash
./build.sh
```

---

## 📊 Test Conversion

Test dengan file yang ada:
```bash
cd /mnt/data_nas/project-bot/convert-lsc-to-jpg

# Test CLI
./run_cli.sh texture/63222_1.lsc -v

# Test batch
./run_cli.sh texture/ -o test_output/ -f jpg

# Cek hasil
ls -lh test_output/
```

---

## 📁 Lokasi File

- **Executable**: `dist/LSCConverterPro`
- **LSC Files**: `texture/*.lsc` (44 files)
- **Output**: `output/` atau folder yang dipilih
- **Source**: `src/gui/main_gui.py`, `src/utils/converter.py`

---

## 💡 Tips

1. **Backup dulu**: Selalu backup file LSC original
2. **Test dulu**: Convert 1 file dulu sebelum batch
3. **Quality 95%**: Sudah cukup untuk kebanyakan kasus
4. **Format Both**: Pilih "Both" kalau mau backup DDS + JPG
5. **CLI untuk Server**: Pakai CLI mode di server tanpa GUI

---

**Happy Converting! 🎉**

Kalau masih ada masalah, coba run dengan verbose mode:
```bash
./dist/LSCConverterPro --verbose 2>&1 | tee log.txt
```
