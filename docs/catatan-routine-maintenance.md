# Catatan Routine Maintenance Repo

## Ringkasan

Routine maintenance memastikan repo dokumentasi ZENITH tetap aktif dan profesional. Proses standar: pull → tambah dokumentasi → commit → push → verifikasi remote hash.

## Tabel Langkah Routine

| Langkah | Perintah | Catatan |
|---------|----------|---------|
| 1 | `git pull origin main` | Sinkronkan dengan remote |
| 2 | Tambah file `docs/catatan-<topic>.md` | Minimal 1 tabel + checklist |
| 3 | `git add . && git commit -m "docs: tambah catatan <topic>"` | Conventional Commits |
| 4 | `git push origin main` | Pastikan credential helper store |
| 5 | `git ls-remote origin HEAD` | Hash remote == `git rev-parse HEAD` |

## Contoh Kode Verifikasi Remote

```bash
git config credential.helper store
git push -u origin main
git ls-remote origin HEAD
git rev-parse HEAD
```

## Checklist Sebelum Push

- [ ] `git status --short` bersih (tidak ada file sensitif .env, auth/, node_modules/, .sqlite, .db, .log, backups/)
- [ ] Pesan commit sesuai Conventional Commits
- [ ] Hash remote sama dengan lokal (`git ls-remote origin HEAD`)
- [ ] Jika PR dibuat: branch → push → open PR → merge → hapus branch

