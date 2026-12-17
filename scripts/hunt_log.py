"""Ringkas log hunt Monster Hunter dari file CSV.

Pemakaian:
    python scripts/hunt_log.py data/contoh-hunt.csv
"""
import csv
import sys
from collections import defaultdict


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def parse_time(text):
    parts = [int(p) for p in str(text).split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    jam, menit, detik = parts
    return jam * 3600 + menit * 60 + detik


def format_time(seconds):
    jam, sisa = divmod(int(seconds), 3600)
    menit, detik = divmod(sisa, 60)
    return f"{jam:02d}:{menit:02d}:{detik:02d}"


def summarize(rows):
    per_monster = defaultdict(lambda: {"hunt": 0, "waktu": 0, "mati": 0})
    for row in rows:
        nama = (row.get("monster") or "?").strip()
        per_monster[nama]["hunt"] += 1
        per_monster[nama]["waktu"] += parse_time(row.get("waktu") or "0")
        per_monster[nama]["mati"] += int(row.get("mati") or 0)
    return per_monster


def main():
    if len(sys.argv) < 2:
        print("Pakai: python scripts/hunt_log.py data/contoh-hunt.csv")
        return
    rows = load(sys.argv[1])
    if not rows:
        print("File kosong atau tidak ada baris data.")
        return

    print(f"{'Monster':22} {'Hunt':>4} {'Rata-rata':>10} {'Mati':>5}")
    print("-" * 45)
    for nama, data in sorted(summarize(rows).items(), key=lambda kv: -kv[1]["hunt"]):
        rata = data["waktu"] // data["hunt"]
        print(f"{nama:22} {data['hunt']:>4} {format_time(rata):>10} {data['mati']:>5}")


if __name__ == "__main__":
    main()
