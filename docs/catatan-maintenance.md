# Catatan Maintenance Hunt Logbook

Hunt Logbook adalah catatan harian untuk aktivitas komit. File ini berisi panduan rutin maintenance dokumen.

| Kolom | Keterangan |
|-------|------------|
| Tanggal | Tanggal update |
| Topik | Nama catatan |
| Commit Hash | Hash commit terkait |

## Contoh Kode

```bash
git -C /path/to/repo log -1 --format=%ci
```

## Checklist Sebelum Commit

- [ ] Periksa `git status --short`
- [ ] Cek file sensitif (.env, auth/, node_modules/, .sqlite, .db, .log, backups/)
- [ ] Gunakan `git config credential.helper store`

