import csv
import sys

import matplotlib.pyplot as plt
import numpy as np

path = sys.argv[1] if len(sys.argv) > 1 else "hasil.csv"


def num(x):
    try:
        v = float(x)
        return v if v > 0 else None   # -1 (Go) dan None/kosong (Python) = dilewati
    except (TypeError, ValueError):
        return None


rows = list(csv.DictReader(open(path, encoding="utf-8")))
n = np.array([float(r["n"]) for r in rows])
it = [num(r["iter_ns"]) for r in rows]
rc = [num(r["rec_ns"]) for r in rows]
calls = [num(r["rec_calls"]) for r in rows]


def exponent(x, y, nmin=100):
    """Kemiringan garis pada grafik log-log: y ~ x^p  ->  p = polyfit(log x, log y)."""
    pts = [(a, b) for a, b in zip(x, y) if b is not None and a >= nmin]
    if len(pts) < 3:
        return None
    a, b = zip(*pts)
    return np.polyfit(np.log(a), np.log(b), 1)[0]


print(f"File: {path}  ({len(rows)} ukuran input)\n")
for name, series in [("Iteratif (waktu)", it), ("Rekursif (waktu)", rc),
                     ("Rekursif (jumlah panggilan)", calls)]:
    p = exponent(n, series)
    print(f"{name:30s} eksponen p = {'-' if p is None else f'{p:.2f}'}")

print("\nCara baca: waktu ~ n^p. p mendekati 1 -> linear Theta(n); p mendekati 4 -> Theta(n^4), dst.")

# grafik linear + log-log
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for a, loglog in zip(ax, [False, True]):
    xr = [(x, y) for x, y in zip(n, rc) if y]
    xi = [(x, y) for x, y in zip(n, it) if y]
    if loglog:
        xr = [p for p in xr if p[0] >= 10]
        xi = [p for p in xi if p[0] >= 10]
    plot = a.loglog if loglog else a.plot
    if xr:
        plot(*zip(*xr), "o-", color="#e0218a", label="Rekursif")
    if xi:
        plot(*zip(*xi), "s-", color="#22b3c7", label="Iteratif (DP)")
    a.set_xlabel("Input size n (x Rp100)")
    a.set_ylabel("Running time (ns)")
    a.set_title("Skala log-log" if loglog else "Skala linear")
    a.grid(alpha=.3, which="both")
    a.legend()
plt.tight_layout()
plt.savefig("grafik_hasil.png", dpi=150)
print("\nGrafik tersimpan: grafik_hasil.png")