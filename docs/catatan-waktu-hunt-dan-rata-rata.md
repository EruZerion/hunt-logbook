# Waktu Hunt dan Rata-rata

Skrip `scripts/hunt_log.py` merangkum log hunt dari CSV. Dua fungsi kecil di dalamnya menentukan semua angka waktu yang tampil: `parse_time` (teks ke detik) dan `format_time` (detik ke `HH:MM:SS`). Memahami keduanya penting sebelum membandingkan hasil antar sesi.

## Cara waktu dibaca

| Input `waktu` | Hasil `parse_time` (detik) | Ditampilkan `format_time` |
| --- | --- | --- |
| `22:14` | `1334` | `00:22:14` |
| `09:51` | `591` | `00:09:51` |
| `1:02:03` | `3723` | `01:02:03` |
| `90` | `90` | `00:01:30` |
| `99:99` | `6039` | `01:40:39` |

Aturannya sederhana: teks dipecah pada `:`, setiap bagian diubah ke `int`, lalu bagian yang kurang dari tiga ditambahi `0` di depan. Artinya `22:14` dibaca **22 menit 14 detik**, bukan 22 jam 14 menit, dan satu angka tanpa `:` (misalnya `90`) berarti **90 detik**. Tidak ada validasi rentang, jadi `99:99` diterima apa adanya (99 menit 99 detik).

## Rata-rata per monster

`summarize()` mengumpulkan total waktu dan jumlah hunt per monster, lalu `main()` membagi total dengan jumlah hunt memakai pembagian bulat:

```python
rata = data["waktu"] // data["hunt"]
```

Karena `//`, sisa detik dibuang ke bawah. Dua hunt `10:00` dan `11:00` menghasilkan rata-rata `00:10:30`, bukan `00:10:30.5`.

## Contoh kode

Dijalankan dari root repo (folder yang berisi `scripts/`):

```python
import sys

sys.path.insert(0, "scripts")
from hunt_log import format_time, parse_time, summarize

print(parse_time("22:14"))   # 1334
print(format_time(1334))     # 00:22:14

rows = [
    {"monster": "Fatalis", "waktu": "10:00", "mati": "1"},
    {"monster": "Fatalis", "waktu": "11:00", "mati": "0"},
]
data = summarize(rows)["Fatalis"]
print(data["hunt"], format_time(data["waktu"] // data["hunt"]))  # 2 00:10:30
```

Menjalankan skrip pada dataset contoh:

```bash
python scripts/hunt_log.py data/contoh-hunt.csv
```

```text
Monster                Hunt  Rata-rata  Mati
---------------------------------------------
Fatalis                   1   00:22:14     2
Kushala Daora             1   00:09:51     0
Nargacuga                 1   00:07:32     1
Zinogre                   1   00:11:05     0
```

## Jebakan umum

- **Lebih dari tiga bagian** (`01:02:03:04`) membuat unpacking `jam, menit, detik = parts` gagal dengan `ValueError`.
- **Nilai bukan angka** di kolom `waktu` atau `mati` juga melempar `ValueError`; skrip belum menangkapnya.
- **Kolom `mati` kosong** aman karena kode memakai `row.get("mati") or 0`.
- **Nama monster dibersihkan dengan `.strip()` tetapi peka huruf besar-kecil**: `Fatalis` dan `fatalis` dihitung sebagai dua monster berbeda.
- **Rata-rata dibulatkan ke bawah**, jadi jangan menjumlahkan kolom rata-rata untuk menebak total waktu.
- Output skrip adalah **tabel teks**, bukan CSV, meskipun diarahkan ke file dengan `>`.

## Checklist

- [ ] Kolom `waktu` diisi format `MM:SS` atau `HH:MM:SS` dan konsisten dalam satu file.
- [ ] Kolom `mati` berisi angka bulat (atau kosong).
- [ ] Nama monster ditulis dengan ejaan dan kapitalisasi yang sama antar baris.
- [ ] Menjalankan `python scripts/hunt_log.py data/contoh-hunt.csv` sebelum commit dan hasilnya masuk akal.
- [ ] Tidak ada data pribadi atau file besar yang ikut tercommit.
