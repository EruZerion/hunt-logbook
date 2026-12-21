<div align="center">

# 🐉 Hunt Logbook

### Jurnal perburuan Monster Hunter: catatan hunt, build armor, dan statistik

[![Status](https://img.shields.io/badge/status-konsep%20%26%20dokumentasi-8A2BE2?style=for-the-badge)](#)
[![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)
[![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge)](#)
[![Made with](https://img.shields.io/badge/made%20with-%E2%9D%A4%20%26%20markdown-ff69b4?style=for-the-badge)](#)

</div>

---

## Tentang

Catatan perburuan yang biasanya cuma adat di kepala sekarang bisa tersimpan rapi: monster apa yang diburu, pakai armor dan senjata apa, berapa waktu tempuhnya, dan hasil material apa saja. Tujuannya sederhana - bikin keputusan build berikutnya berbasis data, bukan perasaan.

> Repo ini berisi **dokumentasi, ide, dan spesifikasi**. Implementasi kode menyusul
> (lihat roadmap) - jadi jangan berharap bisa langsung dijalankan.

## Rencana Fitur

- Log hunt per monster: senjata, armor set, elemen, waktu
- Tabel perbandingan build (skill, defense, element resistance)
- Catatan material & target crafting
- Analisis: monster mana yang paling sering diturunkan
- Ekspor CSV agar bisa dibuka di Excel

## Teknologi

`Markdown · CSV · (rencana: CLI Python)`

## Cuplikan

```text
monster, senjata, elemen, waktu, mati, material
Fatalis, Great Sword, Dragon, 22:14, 2, Fatalis Eye x1
Kushala Daora, Insect Glaive, Ice, 09:51, 0, Daora Gem x1
```

## 📸 Preview

![Preview Hunt Logbook](docs/preview-hunt-logbook.png)

<sub>Ringkasan visual dari README.</sub>

## Roadmap

- [ ] Tulis skema log hunt (kolom & tipe data)
- [ ] Buat contoh dataset 20 hunt
- [ ] Skrip CLI `hunt add` / `hunt stats`
- [ ] Ekspor laporan ke Markdown

## Kontribusi

Ide, koreksi, atau contoh data sangat welcome - lihat [CONTRIBUTING.md](CONTRIBUTING.md).

## Lisensi

[MIT](LICENSE) © 2026 Muhammad Arfan Jordan Nalole
