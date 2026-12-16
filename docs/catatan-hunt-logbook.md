# Catatan Hunt Logbook

Hunt Logbook adalah catatan harian untuk tracking aktivitas penulisan kode. Gunakan sebagai log perkataan (word) dan entri harian.

## Tujuan
Menyimpan catatan setiap proyek, topik, dan checklist agar mudah di-refreskan.

## Struktur
```
docs/
├── faq.md
├── statistik-monster.md
└── catatan-hunt-logbook.md   <-- tambah ini
```

## Penjelasan Singkat
Catatan hunt logbook mencatat apa yang berubah, tanggal, dan commit hash. Harus minimal 1 tabel atau contoh kode.

## Contoh Kode
```bash
git -C /path/to/repo log -1 --format=%ci
```

## Checklist Sebelum Commit
- [ ] Periksa `git status --short`
- [ ] Cek file sensitif (.env, auth/, node_modules/, .sqlite, .db, .log, backups/)
- [ ] Gunakan `git config credential.helper store`

## Tips
- Catatan harian harus tercatat setiap proyek baru.
- Gunakan format: `YYYY-MM-DD | Topik | Komentar | Commit Hash`.
# Commit tambahan untuk branch PR
