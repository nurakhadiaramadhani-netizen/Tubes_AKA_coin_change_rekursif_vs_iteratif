# Analisis Perbandingan Kompleksitas Algoritma Rekursif dan Iteratif (Dynamic Programming) pada Masalah Coin Change: Menghitung Jumlah Cara Pemberian Kembalian pada Vending Machine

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
| **Rekursif** (tanpa *memoization*) | `ways(n, m) = ways(n, m-1) + ways(n - coin[m-1], m)` | $\Theta(n^k)$ untuk $k$ koin tetap; batas atas umum $O\left(\binom{n+k}{k}\right)$. Penyebabnya adalah *overlapping subproblems* yang dihitung berulang |
| **Iteratif** (*Dynamic Programming bottom-up*) | Tabel 1D `dp[0..n]`, setiap jenis koin memperbarui tabel satu kali secara berurutan | $\Theta(n \cdot k)$ (linear $\Theta(n)$ untuk $k$ konstan) |

**Ukuran masukan (*input size*)** *n* merepresentasikan nominal kembalian dalam kelipatan Rp100 ($n = 10$ berarti Rp1.000). Skenario himpunan koin yang diuji:

- **Standar ($k = 4$):** Rp100, Rp200, Rp500, Rp1.000
- **Lengkap ($k = 6$):** Rp100, Rp200, Rp500, Rp1.000, Rp2.000, Rp5.000

## Isi Repository

```text
Tubes_AKA_coin_change_rekursif_vs_iteratif/
├── index.html           # Aplikasi web interaktif tema Barbie (GitHub Pages)
├── coin_change_gui.py   # Aplikasi desktop Python (Tkinter GUI tema Barbie)
├── analisis.py          # Skrip regresi log-log & pembuat grafik dari file CSV
├── hasil_k4.csv         # Data benchmark skenario standar (k = 4)
├── hasil_k6.csv         # Data benchmark skenario lengkap (k = 6)
├── grafik_k4.png        # Grafik running time skala linear & log-log (k = 4)
├── grafik_k6.png        # Grafik running time skala linear & log-log (k = 6)
├── .gitignore           # File cache yang diabaikan Git
└── README.md            # Dokumentasi proyek
```

## Cara Menjalankan

### 1. Melalui Browser (GitHub Pages, tanpa instalasi)

Buka langsung tautan berikut dari browser laptop maupun ponsel:

👉 **[Coin Change Vending Machine Analyzer](https://nurakhadiaramadhani-netizen.github.io/Tubes_AKA_coin_change_rekursif_vs_iteratif/)**

### 2. Aplikasi Desktop Python (GUI)

Membutuhkan Python 3.8+ dengan pustaka bawaan `tkinter`.

```bash
python coin_change_gui.py
```

Fitur utama aplikasi:

1. Antarmuka grafis (GUI) interaktif bertema *Barbie Pink & Cyan*
2. Pilihan mode algoritma: **Iteratif (DP)**, **Rekursif**, atau **Keduanya (bandingkan)**
3. Pengaturan *input size* (satu nominal, atau *benchmark* dengan `n maks` dan `step`)
4. Tabel perbandingan *running time*, jumlah cara kembalian, jumlah panggilan rekursi, dan rasio kecepatan
5. Grafik *running time* (skala linear dan logaritmik) serta ekspor hasil ke `.csv`

> **Catatan:** Algoritma rekursif otomatis dilewati (*skipped*) apabila jumlah pemanggilan fungsi melebihi **3.000.000 panggilan**, supaya perangkat tidak *hang*.

### 3. Analisis Regresi Log-Log dan Grafik

Membutuhkan pustaka `numpy` dan `matplotlib`. **Nama file CSV wajib ditulis** pada perintah:

```bash
pip install numpy matplotlib
python analisis.py hasil_k4.csv
python analisis.py hasil_k6.csv
```

Skrip mencetak **eksponen pertumbuhan $p$** (kemiringan grafik log-log, dengan $T(n) \approx c \cdot n^p$) dan menyimpan grafik ke `grafik_hasil.png`. Ganti nama file keluaran tersebut sebelum menjalankan analisis berikutnya agar tidak tertimpa.

## Hasil Eksperimen dan Ringkasan Analisis

Pengujian *benchmark* dilakukan dengan Python pada kedua skenario koin:

* **Skenario Standar ($k = 4$):** pada $n = 230$ (Rp23.000), algoritma iteratif membutuhkan **55,61 µs**, sedangkan rekursif **630,78 ms** (**11.343,7× lebih lambat**) dengan **2.739.255 panggilan fungsi**. Mulai $n = 240$, rekursi melewati batas 3.000.000 panggilan.
* **Skenario Lengkap ($k = 6$):** pada $n = 150$ (Rp15.000), algoritma iteratif membutuhkan **48,82 µs**, sedangkan rekursif **263,36 ms** (**5.394,0× lebih lambat**) dengan **1.358.177 panggilan fungsi**.

Eksponen pertumbuhan hasil regresi log-log (hanya titik data dengan $n \ge 100$):

| Set Koin | Iteratif (waktu) | Rekursif (waktu) | Rekursif (jumlah panggilan) |
|----------|------------------|------------------|-----------------------------|
| **Standar ($k = 4$)** | $p \approx 0{,}96$ | $p \approx 4{,}07$ | $p \approx 3{,}77$ |
| **Lengkap ($k = 6$)** | $p \approx 1{,}29$ | $p \approx 5{,}15$ | $p \approx 4{,}61$ |

Pembacaan hasil:

* **Iteratif** mendekati linear ($p \approx 1$), sesuai $\Theta(n \cdot k)$. Nilai $p$ sedikit di atas 1 pada $k = 6$ wajar karena waktunya hanya puluhan mikrodetik sehingga rentan *noise* pengukuran.
* **Rekursif** tumbuh polinomial dengan derajat yang naik seiring $k$ (sekitar 4 untuk $k = 4$ dan sekitar 5 untuk $k = 6$), selaras dengan $\Theta(n^k)$. Untuk $k = 6$, nilai empiris masih di bawah 6 karena rentang $n$ yang diuji (sampai 150) belum jauh melampaui pecahan terbesar sehingga suku berorde lebih rendah masih berpengaruh. Eksponen asimtotik baru terlihat pada $n$ yang lebih besar.

### Visualisasi Grafik Running Time

**Set Koin Standar ($k = 4$):**

![Grafik running time Iteratif vs Rekursif untuk k = 4 koin](grafik_k4.png)

**Set Koin Lengkap ($k = 6$):**

![Grafik running time Iteratif vs Rekursif untuk k = 6 koin](grafik_k6.png)

*Cara membaca:* panel kiri memakai skala linear, sehingga kurva rekursif melonjak sementara iteratif hampir datar. Panel kanan memakai skala log-log, sehingga kemiringan garis sama dengan eksponen pertumbuhan $p$ (semakin curam, semakin cepat waktu membengkak).

**Kesimpulan:** algoritma **iteratif (Dynamic Programming)** jauh lebih efisien dan skalabel daripada rekursif murni karena menyimpan hasil sub-masalah di tabel `dp`, sehingga tidak menghitung ulang sub-masalah yang sama (*overlapping subproblems*). Penambahan jumlah pecahan ($k$) hanya berdampak linear pada iteratif, tetapi menaikkan derajat pertumbuhan pada rekursif.

> *Catatan: nilai waktu absolut bergantung pada spesifikasi perangkat, tetapi bentuk kurva dan eksponen kemiringan tetap konsisten.*

## Referensi

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press. ISBN 978-0-262-04630-5. Rujukan untuk notasi asimtotik, analisis rekursi, dan prinsip *dynamic programming*.
2. Levitin, A. (2012). *Introduction to the Design and Analysis of Algorithms* (3rd ed.). Pearson. ISBN 978-0-13-231681-1. Bab 2 (analisis efisiensi algoritma) dan Bab 8 (*dynamic programming*, termasuk contoh *change-making*). Catatan: contoh di buku ini mencari **jumlah koin minimum**, sedangkan proyek ini menghitung **jumlah cara**; yang dirujuk adalah teknik tabel DP-nya.
3. Wright, J. W. (1975). The change-making problem. *Journal of the ACM, 22*(1), 125–128. https://doi.org/10.1145/321864.321874
4. Python Software Foundation. *time — Time access and conversions*: `time.perf_counter()` (pengukur waktu yang dipakai pada benchmark). https://docs.python.org/3/library/time.html#time.perf_counter