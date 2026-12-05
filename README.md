Tugas Besar **Analisis Kompleksitas Algoritma** — Semester Ganjil 2026/2027  
**Demo Web Interaktif (GitHub Pages):** [https://nurakhadiaramadhani-netizen.github.io/Tubes_AKA_coin_change_rekursif_vs_iteratif/](https://nurakhadiaramadhani-netizen.github.io/Tubes_AKA_coin_change_rekursif_vs_iteratif/)

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | Aurelia Gadis Prameswari | 108102500002 |
| 2 | Safira Daffa Amelya | 108102500055 |
| 3 | Nur Akhadia Ramadhani | 108102500033 |

## Deskripsi Singkat

Sebuah *vending machine* harus memberikan kembalian sebesar *N* dengan koin pecahan tertentu. Permasalahan yang dianalisis adalah **menghitung jumlah kombinasi cara berbeda** (urutan koin tidak diperhitungkan) untuk membentuk nominal kembalian tersebut.

Dua pendekatan algoritma dibandingkan dari sisi efisiensi waktu eksekusi (*running time*):

| Algoritma | Ide Penyelesaian | Kompleksitas Waktu |
|-----------|------------------|--------------------|
| **Rekursif** (tanpa *memoization*) | `ways(n, m) = ways(n, m-1) + ways(n - coin[m-1], m)` | $\Theta(n^{k-1})$ hingga $\Theta(n^k)$ untuk $k$ koin tetap; secara umum eksponensial karena *overlapping subproblems* |
| **Iteratif** (*Dynamic Programming bottom-up*) | Tabel 1D `dp[0..n]`, setiap jenis koin memperbarui tabel satu kali secara berurutan | $\Theta(n \cdot k)$ (linear $\Theta(n)$ untuk $k$ konstan) |

**Ukuran masukan (*input size*)** *n* merepresentasikan nominal kembalian dalam kelipatan Rp100 ($n = 10$ berarti Rp1.000). Skenario himpunan koin yang diuji:

- **Standar ($k = 4$):** Rp100, Rp200, Rp500, Rp1.000
- **Lengkap ($k = 6$):** Rp100, Rp200, Rp500, Rp1.000, Rp2.000, Rp5.000

## Isi Repository

```text
Tubes_AKA_coin_change_rekursif_vs_iteratif/
├── index.html           # Aplikasi Web interaktif tema Barbie (GitHub Pages)
├── coin_change_gui.py   # Aplikasi Desktop Python (Tkinter GUI tema Barbie)
├── analisis.py          # Skrip regresi log-log & generator grafik perbandingan dari CSV
├── hasil_k4.csv         # Data hasil benchmark skenario standar (k = 4)
├── hasil_k6.csv         # Data hasil benchmark skenario lengkap (k = 6)
├── grafik_k4.png        # Grafik running time skala linear & log-log (k = 4)
├── grafik_k6.png        # Grafik running time skala linear & log-log (k = 6)
├── .gitignore           # Konfigurasi file cache yang diabaikan Git
└── README.md            # Dokumentasi proyek

```

## Cara Menjalankan

### 1. Melalui Browser (GitHub Pages — Tanpa Instalasi)

Buka langsung tautan berikut dari browser laptop maupun ponsel:

👉 **[Coin Change Vending Machine Analyzer](https://www.google.com/url?sa=E&source=gmail&q=https://nurakhadiaramadhani-netizen.github.io/Tubes_AKA_coin_change_rekursif_vs_iteratif/)**

### 2. Aplikasi Desktop Python (GUI)

Membutuhkan Python 3.8+ dengan pustaka bawaan `tkinter`.

```bash
python coin_change_gui.py

```

Fitur utama aplikasi:

1. Antarmuka grafis (GUI) interaktif bertema *Barbie Pink & Cyan*
2. Pilihan mode algoritma: **Iteratif (DP)**, **Rekursif**, atau **Keduanya (bandingkan)**
3. Pengaturan *input size* dinamis (pengujian satu nominal maupun *benchmark* rentang `n maks` dan `step`)
4. Tabel perbandingan *running time*, jumlah cara kembalian, jumlah panggilan rekursi, dan rasio kecepatan
5. Visualisasi grafik *running time* (skala linear & logaritmik) serta ekspor hasil ke format `.csv`

> **Catatan Keamanan Eksekusi:** Algoritma rekursif otomatis dilewati (*skipped*) apabila jumlah pemanggilan fungsi melebihi **3.000.000 panggilan** untuk mencegah *hang* pada perangkat.

### 3. Analisis Regresi Log-Log & Visualisasi Grafik

Membutuhkan pustaka `numpy` dan `matplotlib`:

```bash
pip install numpy matplotlib
python analisis.py hasil_k4.csv

```

Skrip mencetak **eksponen pertumbuhan $p$** (gradien kemiringan grafik *log-log*, di mana $T(n) \approx c \cdot n^p$) dan menyimpan visualisasi ke `grafik_hasil.png`.

## Hasil Eksperimen & Ringkasan Analisis

Berdasarkan pengujian *benchmark* menggunakan Python pada kedua skenario pecahan koin:

* **Skenario Standar ($k = 4$):** Pada $n = 230$ (Rp23.000), algoritma Iteratif (DP) hanya membutuhkan **55,61 µs**, sedangkan Rekursif membutuhkan **630,78 ms** (**11.343,7× lebih lambat**) dengan **2.739.255 panggilan fungsi**. Memasuki $n \ge 240$, rekursi melampaui batas aman 3.000.000 panggilan.
* **Skenario Lengkap ($k = 6$):** Pada $n = 150$ (Rp15.000), algoritma Iteratif (DP) membutuhkan **48,82 µs**, sedangkan Rekursif membengkak menjadi **263,36 ms** (**5.394,0× lebih lambat**) dengan **1.358.177 panggilan fungsi**.

| Set Koin | Eksponen Pertumbuhan Iteratif ($p$) | Eksponen Pertumbuhan Rekursif ($p$) |
| --- | --- | --- |
| **Standar ($k = 4$)** | $\approx 1,12$ (Linear $\Theta(n)$) | $\approx 4,06$ (Polinomial derajat tinggi $\Theta(n^4)$) |
| **Lengkap ($k = 6$)** | $\approx 1,24$ (Linear $\Theta(n)$) | $\approx 5,08$ (Polinomial derajat tinggi $\Theta(n^5)$) |

### Visualisasi Grafik Running Time

**Set Koin Standar ($k = 4$):**

**Set Koin Lengkap ($k = 6$):**

**Kesimpulan:** Algoritma **Iteratif (Dynamic Programming)** jauh lebih efisien dan skalabel dibandingkan Rekursif murni karena menyimpan hasil sub-masalah di dalam tabel memori `dp`, sehingga menghindari evaluasi berulang (*overlapping subproblems*). Penambahan jumlah pecahan koin ($k$) hanya berdampak linear pada Iteratif ($\Theta(n \cdot k)$), tetapi memperlebar cabang pohon rekursi secara drastis pada Rekursif.

> *Catatan: Nilai waktu absolut dalam nanodetik/milidetik bergantung pada spesifikasi perangkat keras, namun bentuk kurva serta eksponen kemiringan asimtotik tetap konsisten.*

## Referensi

1. **Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C.** (2022). *Introduction to Algorithms* (4th ed.). MIT Press. — *Rujukan utama untuk definisi notasi asimtotik ($\Theta, O, \Omega$), analisis pohon rekursi, serta prinsip Dynamic Programming (Bab 3 & Bab 14).*
2. **Levitin, A.** (2012). *Introduction to the Design and Analysis of Algorithms* (3rd ed.). Pearson. — *Rujukan untuk kerangka analisis efisiensi algoritma non-rekursif vs. rekursif serta desain algoritma berbasis tabel Dynamic Programming (Bab 2 & Bab 8).*
3. **Kleinberg, J., & Tardos, É.** (2006). *Algorithm Design*. Pearson/Addison-Wesley. — *Rujukan mengenai identifikasi struktur sub-masalah tumpang tindih (overlapping subproblems) dan formulasi relasi rekurensi pada persoalan optimasi kombinatorial (Bab 6).*
4. **Sedgewick, R., & Wayne, K.** (2011). *Algorithms* (4th ed.). Addison-Wesley Professional. — *Rujukan untuk analisis empiris waktu eksekusi (running time), hukum pangkat (power-law / kemiringan grafik log-log), dan pengujian skala masukan (Bab 1.4: Analysis of Algorithms).*
5. **Skiena, S. S.** (2020). *The Algorithm Design Manual* (3rd ed.). Springer. — *Rujukan studi kasus pemodelan masalah kombinatorial dan perbandingan trade-off ruang-waktu antara rekursi naif dan pemrograman dinamis (Bab 10).*

