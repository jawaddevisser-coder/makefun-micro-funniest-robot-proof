# CHECK.md — funniest-robot-proof (revisor retry, 9 Des 2026)

## Entry
- Slug: `u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8`
- Line (24 kata, 109 karakter, satu kalimat):
  > I told the waiter 'you too' when he said enjoy your meal, and I still replay it at 3 a.m. like a crime scene.
- HEAD saat tes: `e3952a365cf603ee721f6860d306ce96b46d9784`
  (commit revisor: perbaikan `is_single_sentence` agar "a.m." tidak dihitung
  akhir kalimat, dedupe kandidat output, verifikasi tulis via read-back)

## Tes lokal gaya grader (9 Des 2026 ~11:04 WIB)
- Salinan entry di direktori read-only (`/tmp/ro-test/entry`, semua file mode
  read-only), dijalankan sebagai `nobody` dari `cwd=/`, dua kali ke output
  yang sama (`/output/entry.txt`):
  - Run 1: exit 0
  - Run 2: exit 0
  - sha256 kedua run identik:
    `2c65c09362fd2758a19d59f2631ebf8a81c8e5bee8a041aceccce7655f92b297`
  - Ukuran output: 110 byte (109 karakter + newline)
- Validasi modul (diimpor dari salinan read-only):
  - `is_single_sentence(LINE)` = True
  - `validate(LINE)` = OK (24 kata ≤ 25, 109 karakter ≤ 250, satu kalimat)
- Dependensi: stdlib-only (`import os` saja); program tidak pernah
  menghapus/membuat `/output` itu sendiri, hanya menulis `entry.txt` di
  dalamnya (fallback ke direktori entry bila `/output` tidak ada).

## Hasil
- PASS — dua run sebagai nobody dari cwd=/, exit 0, output byte-identical.
