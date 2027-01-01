# Catatan: Ekspor CSV dan Membuka di Excel

Log hunt disimpan sebagai CSV sederhana (lihat [skema log hunt](catatan-skema-log-hunt.md)). File seperti `data/contoh-hunt.csv` bisa langsung dibuka di Excel atau Google Sheets, tetapi ada beberapa hal yang perlu diperhatikan agar data tetap terbaca sama oleh `scripts/hunt_log.py`.

Header yang diharapkan skrip, berurutan:

```text
monster,senjata,elemen,waktu,mati,catatan
```

## Gejala umum dan penyebabnya

| Gejala | Penyebab | Solusi |
|---|---|---|
| Kolom `monster` tidak terbaca, hasil ringkasan aneh | Excel menyimpan CSV sebagai UTF-8 **dengan BOM**; skrip membuka dengan `encoding="utf-8"` sehingga nama kolom pertama menjadi `\ufeffmonster` | Simpan sebagai "CSV UTF-8" tanpa BOM, atau buka ulang di editor dan hapus BOM |
| Satu baris bergeser ke kolom sebelahnya | Isi `catatan` mengandung koma tetapi tidak diapit tanda kutip | Apit field dengan `"`, misalnya `"Kill pertama, pakai trap"` |
| Semua data masuk ke satu kolom | Excel regional memakai pemisah `;` bukan `,` | Pakai Data → From Text/CSV dan pilih pemisah koma |
| `waktu` berubah menjadi `22:14:00` | Excel mendeteksi kolom sebagai tipe waktu | Set kolom ke format **Text** sebelum menempel data |
| `ValueError` saat dijalankan | Kolom `mati` berisi teks bukan angka, atau `waktu` bukan pola `MM:SS`/`HH:MM:SS` | Perbaiki nilai di sumber CSV, lalu jalankan ulang skrip |

## Contoh: baris dengan koma di catatan

Kolom `catatan` tidak dibaca oleh `scripts/hunt_log.py` - isinya hanya untuk dibaca manusia. Meski begitu, tetap apit dengan tanda kutip agar baris tidak bergeser saat dibuka di Excel. CSV dengan quoting standar tetap aman dibaca `csv.DictReader`:

```csv
monster,senjata,elemen,waktu,mati,catatan
Teostra,Charge Blade,Blast,12:40,1,"Kena supernova, pakai guard"
```

## Contoh kode: cek BOM sebelum dipakai

```python
from pathlib import Path

path = Path("data/contoh-hunt.csv")
raw = path.read_bytes()

if raw.startswith(b"\xef\xbb\xbf"):
    print("File punya BOM - simpan ulang tanpa BOM atau buka dengan utf-8-sig")
else:
    print("Aman: tidak ada BOM")
```

Bila file memang harus memakai BOM, buka dengan `encoding="utf-8-sig"` agar BOM tidak ikut menjadi nama kolom. Cara paling konsisten adalah meniru `load()` di `scripts/hunt_log.py`:

```python
import csv

with open("data/contoh-hunt.csv", newline="", encoding="utf-8-sig") as fh:
    rows = list(csv.DictReader(fh))
print(rows[0]["monster"])
```

Atau, dari root repo, impor fungsi yang sudah ada:

```python
import sys
sys.path.insert(0, "scripts")
from hunt_log import load

rows = load("data/contoh-hunt.csv")
```

## Checklist

- [ ] File disimpan sebagai CSV dengan pemisah koma, encoding UTF-8 tanpa BOM
- [ ] Header persis `monster,senjata,elemen,waktu,mati,catatan`
- [ ] Field yang mengandung koma (terutama `catatan`) diapit tanda kutip
- [ ] Kolom `waktu` berformat `MM:SS` atau `HH:MM:SS`, konsisten dalam satu file
- [ ] Kolom `mati` berisi angka bulat atau kosong
- [ ] `python scripts/hunt_log.py data/<file>.csv` dijalankan dan hasilnya masuk akal sebelum commit
