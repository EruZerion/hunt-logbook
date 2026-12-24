# Catatan: Skrip Ringkasan Hunt

Dokumen ini menjelaskan `scripts/hunt_log.py` - skrip kecil yang membaca log hunt berbentuk CSV lalu mencetak ringkasan per monster. Isinya sesuai kode yang ada di repo, bukan rencana.

## Cara Menjalankan

```bash
python scripts/hunt_log.py data/contoh-hunt.csv
```

Argumen pertama wajib berupa path file CSV. Tanpa argumen, skrip mencetak petunjuk pemakaian dan berhenti.

## Kolom CSV yang Dipakai

Skrip hanya membaca sebagian kolom. Kolom lain dibiarkan untuk kebutuhan manusia.

| Kolom | Dipakai | Keterangan |
|-------|---------|------------|
| `monster` | ya | Nama monster. Baris kosong dihitung sebagai `?`. |
| `senjata` | tidak | Hanya untuk dibaca manual. |
| `elemen` | tidak | Hanya untuk dibaca manual. |
| `waktu` | ya | Durasi hunt, diformat `mm:ss` atau `jj:mm:ss`. |
| `mati` | ya | Jumlah cart/kalah, dijumlahkan per monster. |
| `catatan` | tidak | Bebas teks. |

## Fungsi di Dalam Skrip

| Fungsi | Tugas |
|--------|-------|
| `load(path)` | Membaca CSV sebagai list `dict` lewat `csv.DictReader`. |
| `parse_time(text)` | Mengubah `22:14` atau `1:22:14` menjadi jumlah detik. Bagian yang kurang dari tiga dipad dari kiri, jadi `22:14` berarti 22 menit 14 detik. |
| `format_time(seconds)` | Mengembalikan teks `JJ:MM:SS` dengan nol di depan. |
| `summarize(rows)` | Mengakumulasi `hunt`, total `waktu`, dan total `mati` per monster. |
| `main()` | Mencetak tabel, diurutkan dari jumlah hunt terbanyak. |

## Contoh: Menambah Satu Baris

Tambahkan baris berikut ke `data/contoh-hunt.csv`:

```csv
Rajang,Great Sword,Thunder,12:40,1,Coba build thunder
```

Jalankan lagi skripnya, maka Rajang muncul dengan satu hunt, rata-rata `00:12:40`, dan satu mati.

> Dengan data contoh bawaan, setiap monster hanya punya satu hunt sehingga rata-ratanya sama persis dengan waktu tunggalnya. Rata-rata baru terlihat berbeda setelah ada dua hunt atau lebih untuk monster yang sama.

## Hal yang Perlu Diperhatikan

- Rata-rata memakai pembagian bulat (`//`), jadi sisa detik dibuang ke bawah, bukan dibulatkan.
- Nilai `mati` harus berupa angka. Sel yang bukan angka akan membuat skrip berhenti dengan `ValueError`.
- Format `waktu` harus dipisah titik dua. Nilai seperti `22 menit` tidak dikenali.
- Urutan tabel mengikuti jumlah hunt menurun; bila jumlahnya sama, urutan CSV dipertahankan.

## Checklist Saat Mengubah Skrip

- [ ] Jalankan dengan `data/contoh-hunt.csv` dan pastikan hasilnya masuk akal.
- [ ] Coba satu baris dengan waktu `jj:mm:ss` untuk memastikan pemadanan dari kiri tetap benar.
- [ ] Coba file CSV kosong - skrip harus mencetak pesan, bukan error.
- [ ] Pastikan kolom baru tidak merusak pembacaan kolom lama.
- [ ] Perbarui tabel kolom di dokumen ini bila skrip mulai membaca kolom lain.
