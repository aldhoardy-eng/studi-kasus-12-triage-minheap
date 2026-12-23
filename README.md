# Studi Kasus-12: Sistem Antrean Triage IGD "RS Kanjuruhan Medika"

Repositori ini berisi penyelesaian **Studi Kasus-12** tentang perancangan ulang antrean IGD dari antrean FIFO biasa menjadi **Min-Heap** di atas Array 1D (0-based index) dengan aturan *tie-breaker* FIFO. Pada IGD, pasien dengan tingkat kegawatan lebih tinggi (nilai prioritas lebih kecil) harus ditangani lebih dulu, sedangkan pasien dengan tingkat kegawatan yang sama wajib dilayani secara adil berdasarkan urutan kedatangan paling awal.

## Anggota Kelompok
- [Nama Anggota 1] — [NIM]
- [Nama Anggota 2] — [NIM]
- [Nama Anggota 3] — [NIM]

## Struktur Repositori
- `.gitignore` — mengabaikan artefak cache Python (`__pycache__/`)
- `README.md` — dokumentasi lengkap tracing, audit logika, dan panduan simulasi
- `triage_simulasi.py` — implementasi antrean prioritas Min-Heap dan pencetak pohon *top-down*
- `tahap-1-tracing.png.png` — diagram 4 tahap Array 1D dan Complete Binary Tree

## Tahap 1 — Unplugged Heap Tracing (Array 1D & Complete Binary Tree)

![Tracing Tahap 1](tahap-1-tracing.png.png)

Format tupel yang digunakan: `(level_prioritas, urutan_kedatangan, nama)`, dengan aturan nilai `level_prioritas` lebih kecil berarti lebih kritis.

### Mengapa FIFO Biasa Tidak Cukup untuk IGD?
Karena kalau memakai antrean FIFO murni akan mengakibatkan pasien kritis yang datang belakangan tertahan di belakang kasus ringan, dan ketika kondisi darurat memburuk, waktu tanggap medis menjadi terlambat. Min-Heap memastikan akar (indeks `0`) selalu memegang kasus paling kritis, sedangkan `urutan_kedatangan` menjaga keadilan FIFO saat prioritasnya sama.

### Rincian 4 Tahap Tracing
1. **Insert pasien 1–5 (`Heapify Up` / `Sift-Up`)**
   - Array 1D: `[C3(1,3), D4(2,4), A1(3,1), B2(5,2), E5(4,5)]`
   - Karena kalau pasien baru langsung ditaruh di depan array akan mengakibatkan seluruh elemen lama bergeser dan merusak pemetaan *complete binary tree*, dan ketika itu terjadi, hubungan *parent-child* berbasis indeks tidak lagi valid. Maka pasien baru dimasukkan di akhir array lalu naik lewat *sift-up*.
2. **Insert pasien 6: Fajar `(1,6)` (`Tie-Breaker` FIFO)**
   - Array 1D: `[C3(1,3), D4(2,4), F6(1,6), B2(5,2), E5(4,5), A1(3,1)]`
   - Karena kalau pembandingan hanya memakai `level_prioritas` saja akan mengakibatkan urutan pasien dengan tingkat kegawatan sama menjadi acak (bergantung posisi heap), dan ketika dua pasien kritis sama-sama bernilai `1`, antrean bisa melompati pasien yang datang lebih dulu. Menambahkan `urutan_kedatangan` membuat Citra `(1,3)` tetap di akar karena `3 < 6`.
3. **`extract_min()` ke-1 (keluar: Citra)**
   - Array 1D: `[F6(1,6), D4(2,4), A1(3,1), B2(5,2), E5(4,5)]`
   - Karena kalau akar langsung dihapus tanpa menggantinya dengan elemen terakhir akan mengakibatkan lubang di indeks `0`, dan ketika lubang itu dibiarkan atau ditambal dengan geser kiri massal, waktu prosesnya membengkak serta bentuk pohon terputus. Memindahkan elemen terakhir ke indeks `0` lalu *sift-down* menjaga bentuk heap tetap utuh.
4. **`extract_min()` ke-2 (keluar: Fajar)**
   - Array 1D: `[D4(2,4), E5(4,5), A1(3,1), B2(5,2)]`
   - Karena kalau setelah *extract* tidak dilakukan *sift-down* ulang akan mengakibatkan elemen dari ekor array yang mungkin berkasus ringan tetap nongkrong di puncak, dan ketika pasien berikutnya dipanggil, antrean salah mendahulukan kasus yang kurang kritis.

## Tahap 2 — Diskusi & Audit Bug Logika

### Pertanyaan 1: Perhitungan 0-based index jika Fajar berada di indeks `i = 4`
- **Parent:** `(4 - 1) // 2 = 1`
- **Left Child:** `2 * 4 + 1 = 9`
- **Right Child:** `2 * 4 + 2 = 10`
- **Penjelasan sebab-akibat:** karena kalau rumus indeks dipakai mentah-mentah tanpa cek batas panjang array akan mengakibatkan akses di luar jangkauan (*index out of range*), dan ketika program membaca indeks `9` atau `10` pada array yang panjangnya lebih kecil, eksekusi bisa berhenti dengan error. Artinya, secara matematis rumusnya benar, tetapi secara praktis simpul di `i = 4` tidak punya anak.

### Pertanyaan 2: Mengapa `extract_min()` memindahkan elemen terakhir ke indeks `0` lalu `sift-down`?
- Karena kalau memakai penghapusan langsung di indeks `0` lalu menggeser semua elemen ke kiri akan mengakibatkan biaya waktu `O(n)`, dan ketika jumlah pasien di IGD membludak, setiap panggilan keluar akan terasa berat. Sebaliknya, memindahkan elemen terakhir ke indeks `0` lalu *sift-down* mempertahankan struktur *complete binary tree* dalam `O(log n)`.

## Tahap 3 — Simulasi Singkat di Python

Jalankan simulasi dari folder proyek:

```bash
python triage_simulasi.py
