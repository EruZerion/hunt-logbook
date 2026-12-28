# Catatan Material & Crafting

Catatan untuk menelusuri **material** dan **target crafting** saat mengumpulkan monster Hunter.

## Tabel Perbandingan Build

| Skill | Defense | Element Resistance |
| --- | --- | --- |
| Senjata A | 15 | Fire |
| Armor B | 12 | Water |
| Senjata C | 20 | Ice |

## Material & Target Crafting

- **Material**: Gabungkan item dari senjata dan armor untuk membuat target.
- **Target**: Tentukan target yang perlu diselesaikan berdasarkan material yang tersedia.
- Catatan material & target crafting di `catatan-skema-log-hunt.md`.

## Ekspor CSV

Ekspor data ke CSV agar bisa dibuka di Excel (hanya via `python scripts/hunt_log.py data/contoh-hunt.csv`). Tidak ada flag `--export` di script; hasil bisa diarahkan ke file dengan redirection:
```bash
python scripts/hunt_log.py data/contoh-hunt.csv > examples/material-export.csv
```

## Checklist
- [ ] Catatan material terdokumentasi
- [ ] Target crafting terdefinisi
- [ ] CSV ekspor valid

## Tips
- Gunakan tabel kolom: `monster`, `senjata`, `elemen`, `waktu`, `mati`, `catatan`.
- Catatan harian harus tercatat setiap proyek baru.
