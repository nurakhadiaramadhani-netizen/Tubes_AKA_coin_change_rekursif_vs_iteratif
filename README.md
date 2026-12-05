# Analisis Perbandingan Kompleksitas Algoritma Rekursif dan Iteratif (Dynamic Programming) pada Masalah Coin Change: Menghitung Jumlah Cara Pemberian Kembalian pada Vending Machine

Tugas Besar **Analisis Kompleksitas Algoritma** — Semester Ganjil 2026/2027

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | Aurelia Gadis Prameswari | 108102500002 |
| 2 | Safira Daffa Amelya | 108102500055 |
| 3 | Nur Akhadia Ramadhani | 108102500033 |

## Deskripsi Singkat

Sebuah vending machine harus memberikan kembalian sebesar *N* dengan koin pecahan tertentu. Masalah yang dibahas: **berapa banyak cara berbeda** (kombinasi, urutan tidak diperhitungkan) untuk membentuk nominal tersebut.

Dua algoritma dibandingkan dari sisi efisiensi waktu:

| Algoritma | Ide | Kompleksitas waktu |
|-----------|-----|--------------------|
| **Rekursif** (tanpa memoization) | `ways(n, m) = ways(n, m-1) + ways(n - coin[m-1], m)` | Θ(nᵏ) untuk k koin tetap; secara umum eksponensial (jumlah panggilan ≈ C(n+k, k)) |
| **Iteratif** (Dynamic Programming bottom-up) | Tabel `dp[0..n]`, tiap koin memperbarui tabel sekali | Θ(n·k) |

**Input size** *n* = nominal kembalian dalam kelipatan Rp100 (n = 10 berarti Rp1.000).
Set koin yang tersedia:

- **Standar (k = 4):** Rp100, 200, 500, 1000
- **Lengkap (k = 6):** Rp100, 200, 500, 1000, 2000, 5000

## Isi Repository

```
.
├── coin_change_gui.py   # Aplikasi Python (GUI tema Barbie) - tabel & grafik running time
├── analisis.py          # Menghitung eksponen pertumbuhan & menggambar grafik dari CSV
├── hasil_k4.csv         # Contoh data hasil benchmark (4 koin)
└── README.md
```

> Tambahkan `main.go` (versi Go, menu terminal) dan file CSV/grafik lain jika ada.

## Cara Menjalankan

### Aplikasi Python (GUI)

Butuh Python 3.8+ dengan tkinter (sudah termasuk di Windows/Mac).

```bash
python coin_change_gui.py
```

Fitur aplikasi:

1. Antarmuka utama (GUI)
2. Pilihan algoritma: iteratif, rekursif, atau keduanya
3. Input size dapat ditentukan (satu ukuran, atau benchmark dengan *n* maks dan *step*)
4. Tabel perbandingan running time iteratif vs rekursif
5. Grafik running time (skala linear/logaritmik) dan ekspor CSV

> Rekursif otomatis dilewati jika melebihi 3.000.000 panggilan fungsi agar tidak membuat komputer hang.

### Analisis hasil benchmark

```bash
pip install numpy matplotlib
python analisis.py hasil_k4.csv
```

Skrip mencetak **eksponen pertumbuhan** (kemiringan grafik log-log; waktu ≈ c·nᵖ) dan menyimpan `grafik_hasil.png`.

### Versi Go (jika disertakan)

```bash
go run main.go                              # mode menu
go run main.go -auto 1000 50 1 hasil.csv    # mode otomatis: n maks, step, set koin, file keluaran
```

## Hasil Singkat

Contoh hasil (versi Go, 4 koin): pada n = 1000 algoritma iteratif membutuhkan ≈ 4,4 µs, sedangkan rekursif ≈ 1,56 detik dengan ≈ 865 juta panggilan fungsi.

| Set koin | Eksponen iteratif | Eksponen rekursif |
|----------|-------------------|-------------------|
| 4 koin | ≈ 1,0 (linear) | ≈ 3,9 (≈ n⁴) |
| 6 koin | ≈ 1,0 (linear) | ≈ 5,0 (≈ n⁵) |

### Visualisasi Grafik Running Time
**Set Koin Standar ($k = 4$):**
![Grafik Hasil k=4](grafik_k4.png)

**Set Koin Lengkap ($k = 6$):**
![Grafik Hasil k=6](grafik_k6.png)

Kesimpulan: untuk masalah ini, algoritma iteratif (DP) jauh lebih efisien karena menghindari penghitungan ulang subpersoalan yang sama pada rekursi naif. Selisihnya melebar cepat seiring bertambahnya *n* dan jumlah koin *k*.

> Waktu absolut bergantung pada spesifikasi komputer; bentuk kurva dan eksponen pertumbuhan tetap sama.

## Referensi

## Referensi

1. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C.** (2022). *Introduction to Algorithms* (4th ed.). MIT Press. — *Rujukan utama untuk definisi notasi asimtotik ($\Theta, O, \Omega$), analisis pohon rekursi, serta prinsip Dynamic Programming (Bab 3 & Bab 14).*
2. **Levitin, A.** (2012). *Introduction to the Design and Analysis of Algorithms* (3rd ed.). Pearson. — *Rujukan untuk kerangka analisis efisiensi algoritma non-rekursif vs. rekursif serta desain algoritma berbasis tabel Dynamic Programming (Bab 2 & Bab 8).*
3. **Kleinberg, J., & Tardos, É.** (2006). *Algorithm Design*. Pearson/Addison-Wesley. — *Rujukan mengenai identifikasi struktur sub-masalah tumpang tindih (overlapping subproblems) dan formulasi relasi rekurensi pada persoalan optimasi kombinatorial (Bab 6).*
4. **Sedgewick, R., & Wayne, K.** (2011). *Algorithms* (4th ed.). Addison-Wesley Professional. — *Rujukan untuk analisis empiris waktu eksekusi (running time), hukum pangkat (power-law / kemiringan grafik log-log), dan pengujian skala masukan (Bab 1.4: Analysis of Algorithms).*
5. **Skiena, S. S.** (2020). *The Algorithm Design Manual* (3rd ed.). Springer. — *Rujukan studi kasus pemodelan masalah kombinatorial dan perbandingan trade-off ruang-waktu antara rekursi naif dan pemrograman dinamis (Bab 10).*