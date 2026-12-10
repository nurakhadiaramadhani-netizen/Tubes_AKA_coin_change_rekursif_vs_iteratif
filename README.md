# Perbandingan Kompleksitas Algoritma Rekursif dan Iteratif (Dynamic Programming) pada Masalah Coin Change

Tugas Besar Mata Kuliah **Analisis Kompleksitas Algoritma** (Semester Ganjil 2026/2027)  
**Demo Web (GitHub Pages):** https://nurakhadiaramadhani-netizen.github.io/Tubes_AKA_coin_change_rekursif_vs_iteratif/

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | Aurelia Gadis Prameswari | 108102500002 |
| 2 | Safira Daffa Amelya | 108102500055 |
| 3 | Nur Akhadia Ramadhani | 108102500033 |

## Latar Belakang Masalah

Sebuah *vending machine* perlu memberikan kembalian sebesar $N$ menggunakan pecahan koin yang tersedia. Permasalahan yang dikaji adalah **menghitung jumlah kombinasi cara berbeda** (urutan koin tidak diperhitungkan) untuk menyusun nominal kembalian tersebut.

Dua pendekatan algoritma dibandingkan berdasarkan pertumbuhan waktu eksekusi (*running time*):

| Algoritma | Relasi / Pendekatan | Kompleksitas Waktu |
|-----------|---------------------|--------------------|
| **Rekursif** (tanpa *memoization*) | `ways(n, m) = ways(n, m-1) + ways(n - coin[m-1], m)` | $\Theta(n^k)$ untuk $k$ koin tetap; batas atas umum $O\left(\binom{n+k}{k}\right)$ akibat evaluasi berulang pada *overlapping subproblems* |
| **Iteratif** (*Dynamic Programming bottom-up*) | Pembaruan tabel 1D `dp[0..n]` secara berurutan untuk setiap pecahan koin | $\Theta(n \cdot k)$ (linear $\Theta(n)$ untuk $k$ konstan) |

Ukuran masukan (*input size*) $n$ menyatakan nominal kembalian dalam kelipatan Rp100 (misalnya $n = 10$ untuk Rp1.000). Pengujian dilakukan pada dua himpunan koin:

- **Standar ($k = 4$):** Rp100, Rp200, Rp500, Rp1.000
- **Lengkap ($k = 6$):** Rp100, Rp200, Rp500, Rp1.000, Rp2.000, Rp5.000

## Struktur Repository

```text
Tubes_AKA_coin_change_rekursif_vs_iteratif/
├── index.html           # Antarmuka simulasi berbasis web (GitHub Pages)
├── coin_change_gui.py   # Aplikasi desktop Python menggunakan Tkinter
├── analisis.py          # Skrip regresi log-log dan visualisasi grafik dari CSV
├── hasil_k4.csv         # Data benchmark himpunan koin standar (k = 4)
├── hasil_k6.csv         # Data benchmark himpunan koin lengkap (k = 6)
├── grafik_k4.png        # Grafik perbandingan running time (k = 4)
├── grafik_k6.png        # Grafik perbandingan running time (k = 6)
├── .gitignore           # Daftar file cache yang diabaikan Git
└── README.md            # Dokumentasi proyek
```

## Cara Menjalankan

### 1. Versi Web (GitHub Pages)

Dapat dijalankan langsung melalui browser tanpa instalasi pustaka tambahan pada tautan berikut:  
https://nurakhadiaramadhani-netizen.github.io/Tubes_AKA_coin_change_rekursif_vs_iteratif/

### 2. Aplikasi Desktop Python (`coin_change_gui.py`)

Membutuhkan Python 3.8 atau lebih baru dengan pustaka bawaan `tkinter`.

```bash
python coin_change_gui.py
```

Fungsionalitas aplikasi meliputi:
- Pemilihan himpunan koin ($k = 4$ atau $k = 6$) dan mode algoritma (Iteratif, Rekursif, atau Keduanya).
- Pengujian untuk satu nilai $n$ maupun *benchmark* rentang ukuran masukan (`n maks` dan `step`).
- Tabel perbandingan waktu eksekusi, jumlah kombinasi kembalian, jumlah pemanggilan fungsi rekursif, serta rasio kecepatan.
- Grafik *running time* dalam skala linear maupun logaritmik serta ekspor hasil ke format `.csv`.

*Catatan: Eksekusi algoritma rekursif dibatasi maksimal 3.000.000 pemanggilan fungsi per kasus uji untuk mencegah beban berlebih pada memori dan CPU.*

### 3. Analisis Regresi Log-Log (`analisis.py`)

Membutuhkan pustaka `numpy` dan `matplotlib`:

```bash
pip install numpy matplotlib
python analisis.py hasil_k4.csv
python analisis.py hasil_k6.csv
```

Skrip ini menghitung gradien kemiringan grafik *log-log* untuk memperoleh eksponen pertumbuhan empiris $p$ pada model $T(n) \approx c \cdot n^p$, lalu menyimpan visualisasinya ke `grafik_hasil.png` (hasil pengujian untuk kedua himpunan koin telah diarsipkan pada repositori ini sebagai `grafik_k4.png` dan `grafik_k6.png`).

## Hasil Pengujian dan Analisis

Pengukuran dilakukan menggunakan `time.perf_counter()` pada lingkungan Python:

- **Himpunan Koin Standar ($k = 4$):** Pada $n = 230$ (Rp23.000), algoritma iteratif memerlukan **55,61 µs**, sedangkan rekursif memerlukan **630,78 ms** (**11.343,7× lebih lambat**) dengan **2.739.255 pemanggilan fungsi**. Mulai $n = 240$, rekursi melewati batas 3.000.000 pemanggilan.
- **Himpunan Koin Lengkap ($k = 6$):** Pada $n = 150$ (Rp15.000), algoritma iteratif memerlukan **48,82 µs**, sedangkan rekursif memerlukan **263,36 ms** (**5.394,0× lebih lambat**) dengan **1.358.177 pemanggilan fungsi**.

Eksponen pertumbuhan hasil regresi *log-log* untuk titik uji $n \ge 100$:

| Himpunan Koin | Iteratif (Waktu) | Rekursif (Waktu) | Rekursif (Jumlah Panggilan) |
|---------------|------------------|------------------|-----------------------------|
| **Standar ($k = 4$)** | $p \approx 0{,}96$ | $p \approx 4{,}07$ | $p \approx 3{,}77$ |
| **Lengkap ($k = 6$)** | $p \approx 1{,}29$ | $p \approx 5{,}15$ | $p \approx 4{,}61$ |

### Pembahasan Singkat

1. **Pertumbuhan Iteratif ($\Theta(n \cdot k)$):** Nilai eksponen empiris berada di sekitar $p \approx 1$, yang mengonfirmasi pertumbuhan waktu linear terhadap $n$. Nilai $p = 1{,}29$ pada $k = 6$ dipengaruhi oleh fluktuasi *overhead* sistem karena waktu eksekusi berada pada orde puluhan mikrodetik.
2. **Pertumbuhan Rekursif ($\Theta(n^k)$):** Derajat polinomial meningkat seiring bertambahnya jumlah pecahan koin ($p \approx 4{,}07$ untuk $k = 4$ dan $p \approx 5{,}15$ untuk $k = 6$). Pada $k = 6$, nilai empiris masih sedikit di bawah 6 karena rentang $n \le 150$ belum cukup besar dibandingkan nilai pecahan maksimum ($50 \times \text{Rp100}$), sehingga suku berorde lebih rendah masih memengaruhi gradien.

### Grafik Running Time

**Himpunan Koin Standar ($k = 4$):**

![Grafik running time Iteratif vs Rekursif untuk k = 4 koin](grafik_k4.png)

**Himpunan Koin Lengkap ($k = 6$):**

![Grafik running time Iteratif vs Rekursif untuk k = 6 koin](grafik_k6.png)

Panel kiri menggunakan skala linear yang memperlihatkan lonjakan kurva rekursif terhadap kurva iteratif yang landai, sedangkan panel kanan menggunakan skala *log-log* dengan kemiringan garis merepresentasikan eksponen pertumbuhan $p$.

## Kesimpulan

Pendekatan **iteratif (*Dynamic Programming*)** terbukti jauh lebih efisien dibandingkan rekursif murni pada permasalahan *Coin Change*. Penyimpanan hasil sub-masalah di dalam larik `dp` menghilangkan komputasi berulang (*overlapping subproblems*), sehingga penambahan variasi pecahan koin hanya berdampak linear terhadap waktu eksekusi, berbeda dengan rekursi naif yang mengalami pertumbuhan polinomial berderajat tinggi seiring bertambahnya $k$.

## Referensi

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press. ISBN 978-0-262-04630-5.
2. Levitin, A. (2012). *Introduction to the Design and Analysis of Algorithms* (3rd ed.). Pearson. ISBN 978-0-13-231681-1.
3. Wright, J. W. (1975). The change-making problem. *Journal of the ACM*, 22(1), 125–128. https://doi.org/10.1145/321864.321874
4. Python Software Foundation. *time — Time access and conversions (`time.perf_counter`)*. https://docs.python.org/3/library/time.html#time.perf_counter