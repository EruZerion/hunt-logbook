# Skema Log Hunt

Repo ini mencatat aktivitas hunt Monster Hunter: World dalam file CSV. Setiap baris merepresentasikan satu sesi hunt dengan kolom berikut:

| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| `monster` | teks | Nama monster yang diburu |
| `senjata` | teks | Senjata digunakan |
| `elemen` | teks | Elemen monster (Dragon, Ice, Thunder, Water) |
| `waktu` | waktu | Durasi hunt (format HH:MM:SS) |
| `mati` | bulat | Jumlah kematian atau upaya gagal (0/1) |
| `catatan` | teks | Catatan tambahan (strategi, hasil material) |

Data contoh dari `data/contoh-hunt.csv`:

```
monster,senjata,elemen,waktu,mati,catatan
Fatalis,Great Sword,Dragon,22:14,2,Latihan akhir
Kushala Daora,Insect Glaive,Ice,09:51,0,Build ice
Nargacuga,Long Sword,Thunder,07:32,1,Hindari ekor
Zinogre,Dual Blades,Water,11:05,0,Kuasai pola
```

## Contoh Kode

Menjalankan skrip ringkasan dari `scripts/hunt_log.py`:

```bash
python scripts/hunt_log.py data/contoh-hunt.csv
```

Output contoh:

```
Monster              Hunt  Rata-rata  Mati
---------------------------------------------
Fatalis                 3     07:22     2
Kushala Daora           1     09:51     0
Nargacuga               1     07:32     1
Zinogre                 1    11:05     0
```

## Checklist Sebelum Commit

- [ ] File `docs/catatan-skema-log-hunt.md` dibuat dan isi sesuai skema CSV aktual
- [ ] Tabel menampilkan 6 kolom sesuai `data/contoh-hunt.csv`
- [ ] Contoh kode `python scripts/hunt_log.py data/contoh-hunt.csv` menghasilkan output yang sesuai
- [ ] Tidak ada file sensitif (`.env`, `auth/`, `node_modules/`, `.sqlite`, `.db`, `.log`, `backups/`) yang tercommit
- [ ] Pesan commit mengikuti konvensi: `docs: tambah catatan skema log hunt`
