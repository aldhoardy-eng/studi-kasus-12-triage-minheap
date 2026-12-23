# Studi Kasus-12: Sistem Antrean Triage IGD "RS Kanjuruhan Medika"

Repositori ini berisi penyelesaian **Studi Kasus-12** tentang perancangan ulang antrean IGD dari antrean FIFO biasa menjadi **Min-Heap** di atas Array 1D (0-based index) dengan aturan *tie-breaker* urutan kedatangan (FIFO untuk level prioritas yang sama). Proyek ini mencakup dokumentasi tracing Tahap 1, jawaban audit & diskusi Tahap 2, serta simulasi Python Tahap 3.

## Anggota Kelompok
- [Reginaldo H. Ardi]
- [250403010009]

## Struktur Repositori
- `.gitignore` — mengabaikan artefak cache Python (`__pycache__/`)
- `README.md` — dokumentasi proyek, hasil tracing, dan panduan menjalankan simulasi
- `triage_simulasi.py` — implementasi `TaskPriorityQueue` berbasis Min-Heap dan visualisasi pohon *top-down*
- `tahap-1-tracing.drawio` — file sumber diagram draw.io untuk Tahap 1
- `tracing-tahap-1/tahap-1-tracing.png` — ekspor gambar diagram Array 1D dan Complete Binary Tree

## Tahap 1 — Unplugged Heap Tracing (Array 1D & Complete Binary Tree)

![Tracing Tahap 1](tracing-tahap-1/tahap-1-tracing.png.png)

Format tupel yang digunakan: `(level_prioritas, urutan_kedatangan, nama)` dengan aturan nilai `level_prioritas` lebih kecil berarti lebih kritis.

1. **Insert pasien 1–5 (`Heapify Up` / `Sift-Up`)**
   - Array 1D: `[C3(1,3), D4(2,4), A1(3,1), B2(5,2), E5(4,5)]`
2. **Insert pasien 6: Fajar `(1,6)` (`Tie-Breaker`)**
   - Array 1D: `[C3(1,3), D4(2,4), F6(1,6), B2(5,2), E5(4,5), A1(3,1)]`
   - `Citra (1,3)` tetap berada di indeks `0` karena tiba lebih dulu (`arrival 3 < 6`).
3. **`extract_min()` ke-1 (keluar: Citra)**
   - Elemen terakhir `A1(3,1)` dipindahkan ke indeks `0`, lalu dilakukan `sift-down` terhadap anak terkecil `F6(1,6)`.
   - Array 1D: `[F6(1,6), D4(2,4), A1(3,1), B2(5,2), E5(4,5)]`
4. **`extract_min()` ke-2 (keluar: Fajar)**
   - Elemen terakhir `E5(4,5)` dipindahkan ke indeks `0`, lalu dilakukan `sift-down` terhadap anak terkecil `D4(2,4)`.
   - Array 1D: `[D4(2,4), E5(4,5), A1(3,1), B2(5,2)]`

## Tahap 2 — Diskusi & Audit Bug Logika

1. **Rumus 0-based index jika Fajar berada di indeks `i = 4`:**
   - **Parent:** `(i - 1) // 2 = (4 - 1) // 2 = 1`
   - **Left Child:** `2 * i + 1 = 2 * 4 + 1 = 9`
   - **Right Child:** `2 * i + 2 = 2 * 4 + 2 = 10`
2. **Mengapa `extract_min()` memindahkan elemen terakhir ke indeks `0` lalu `sift-down`?**
   - Menghapus indeks `0` lalu menggeser seluruh elemen ke kiri memakan waktu `O(n)` dan merusak bentuk *complete binary tree*.
   - Memindahkan elemen terakhir ke indeks `0` menjaga struktur *complete binary tree* dan memulihkan properti Min-Heap lewat `sift-down` dalam `O(log n)`.

## Tahap 3 — Simulasi Singkat di Python

Pastikan Python 3 sudah terpasang, lalu jalankan perintah berikut di terminal:

```bash
python triage_simulasi.py