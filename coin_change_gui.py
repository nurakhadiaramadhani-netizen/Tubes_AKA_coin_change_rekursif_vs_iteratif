import csv
import math
import queue
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# ----------------------------------------------------------------------------
# 1. ALGORITMA
# ----------------------------------------------------------------------------
COIN_SETS = [
    ("Standar  (Rp100, 200, 500, 1000)  k=4", [1, 2, 5, 10]),
    ("Lengkap  (Rp100 - Rp5000)  k=6", [1, 2, 5, 10, 20, 50]),
]
REC_LIMIT = 3_000_000   # batas panggilan rekursi agar laptop tidak "ngos-ngosan"
MAX_N = 20_000

sys.setrecursionlimit(60_000)


class LimitExceeded(Exception):
    pass


def ways_recursive(coins, n, limit=REC_LIMIT):
    """Rekursif murni (tanpa memoization):
    ways(n, m) = ways(n, m-1) + ways(n - coin[m-1], m).  Return (jumlah_cara, jumlah_panggilan)."""
    calls = [0]

    def f(amount, m):
        calls[0] += 1
        if calls[0] > limit:
            raise LimitExceeded
        if amount == 0:
            return 1
        if amount < 0 or m <= 0:
            return 0
        return f(amount, m - 1) + f(amount - coins[m - 1], m)

    return f(n, len(coins)), calls[0]


def ways_iterative(coins, n):
    """Iteratif - Dynamic Programming bottom-up, Theta(n*k)."""
    dp = [0] * (n + 1)
    dp[0] = 1
    for c in coins:
        for a in range(c, n + 1):
            dp[a] += dp[a - c]
    return dp[n]


def measure(fn, min_time=0.02, max_reps=1 << 18):
    """Rata-rata waktu (ns) per eksekusi; diulang sampai total >= min_time."""
    reps = 1
    while True:
        t0 = time.perf_counter_ns()
        for _ in range(reps):
            fn()
        el = time.perf_counter_ns() - t0
        if el >= min_time * 1e9 or reps >= max_reps:
            return el / reps
        reps *= 4


def run_case(coins, n, do_iter=True, do_rec=True):
    r = {"n": n, "ways": None, "iter_ns": None, "rec_ns": None,
         "rec_calls": None, "skipped": False, "match": True}
    if do_iter:
        r["ways"] = ways_iterative(coins, n)
        r["iter_ns"] = measure(lambda: ways_iterative(coins, n))
    if do_rec:
        try:
            w, calls = ways_recursive(coins, n)
            r["rec_calls"] = calls
            if do_iter and w != r["ways"]:
                r["match"] = False
            r["ways"] = w
            r["rec_ns"] = measure(lambda: ways_recursive(coins, n))
        except LimitExceeded:
            r["skipped"] = True
    return r


# ----------------------------------------------------------------------------
# 2. TEMA & UTILITAS TAMPILAN
# ----------------------------------------------------------------------------
BG = "#FFE9F3"        # soft pink
CARD = "#FFFFFF"
PINK = "#FF4FA3"      # barbie pink
PINK_D = "#E0218A"
PINK_S = "#FFC2DE"
PINK_XS = "#FFF3F9"
CYAN = "#4FD6E6"
CYAN_D = "#22B3C7"
CYAN_S = "#D7F7FB"
TEXT = "#7A1F52"

FONT = ("Comic Sans MS", 10)
FONT_B = ("Comic Sans MS", 10, "bold")
FONT_T = ("Comic Sans MS", 22, "bold")
FONT_S = ("Comic Sans MS", 9)


def fmt_time(ns):
    if ns is None:
        return "-"
    if ns < 1e3:
        return f"{ns:.0f} ns"
    if ns < 1e6:
        return f"{ns / 1e3:.2f} µs"
    if ns < 1e9:
        return f"{ns / 1e6:.2f} ms"
    return f"{ns / 1e9:.2f} s"


def cute_button(parent, text, cmd, bg=PINK, hover=PINK_D, fg="white", **kw):
    b = tk.Button(parent, text=text, command=cmd, bg=bg, fg=fg, activebackground=hover,
                  activeforeground=fg, relief="flat", bd=0, cursor="hand2",
                  font=FONT_B, padx=12, pady=6, **kw)
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=bg))
    return b


def card(parent, title, accent=PINK):
    outer = tk.Frame(parent, bg=CARD, highlightbackground=accent, highlightthickness=2)
    tk.Label(outer, text=title, bg=accent, fg="white", font=FONT_B,
             anchor="w", padx=10, pady=3).pack(fill="x")
    inner = tk.Frame(outer, bg=CARD, padx=10, pady=6)
    inner.pack(fill="both", expand=True)
    return outer, inner


# ----------------------------------------------------------------------------
# 3. APLIKASI
# ----------------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("♡ Coin Change Vending Machine ♡")
        self.geometry("1180x820")
        self.minsize(980, 780)
        self.configure(bg=BG)

        self.rows = []
        self.q = queue.Queue()
        self.busy = False

        self.var_set = tk.IntVar(value=0)
        self.var_algo = tk.StringVar(value="both")
        self.var_n = tk.StringVar(value="100")
        self.var_max = tk.StringVar(value="250")
        self.var_step = tk.StringVar(value="10")
        self.var_log = tk.BooleanVar(value=True)

        self._style()
        self._header()
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=14, pady=(8, 4))
        self._left(body)
        self._right(body)
        self.status = tk.Label(self, text="✿ Siap! Pilih pengaturan lalu klik tombol pink ✿",
                               bg=PINK_S, fg=TEXT, font=FONT, anchor="w", padx=14, pady=5)
        self.status.pack(fill="x", side="bottom")
        self.show_tab("table")
        self.after(60, self._poll)

    # ---------- style ----------
    def _style(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT,
                    rowheight=28, font=FONT, borderwidth=0)
        s.configure("Treeview.Heading", background=PINK, foreground="white", font=FONT_B,
                    relief="flat", padding=6)
        s.map("Treeview.Heading", background=[("active", PINK_D)])
        s.map("Treeview", background=[("selected", CYAN)], foreground=[("selected", "white")])
        s.configure("Pink.Horizontal.TProgressbar", troughcolor=PINK_S, background=CYAN_D,
                    bordercolor=PINK_S, lightcolor=CYAN, darkcolor=CYAN_D)
        s.configure("Vertical.TScrollbar", background=PINK_S, troughcolor=PINK_XS,
                    bordercolor=PINK_XS, arrowcolor=PINK_D)

    # ---------- header ----------
    def _header(self):
        h = tk.Frame(self, bg=PINK)
        h.pack(fill="x")
        tk.Label(h, text="♡  Coin Change Vending Machine  ♡", bg=PINK, fg="white",
                 font=FONT_T).pack(pady=(10, 0))
        tk.Label(h, text="✧ Rekursif  vs  Iteratif (Dynamic Programming) ✧   "
                         "menghitung jumlah cara kembalian",
                 bg=PINK, fg=CYAN_S, font=FONT).pack(pady=(0, 10))
        tk.Frame(self, bg=CYAN, height=6).pack(fill="x")

    # ---------- panel kiri ----------
    def _left(self, body):
        # panel kiri dibuat bisa di-scroll (scrollbar + roda mouse/touchpad)
        outer = tk.Frame(body, bg=BG, width=362)
        outer.pack(side="left", fill="y", padx=(0, 12))
        outer.pack_propagate(False)
        lcanvas = tk.Canvas(outer, bg=BG, highlightthickness=0)
        lsb = ttk.Scrollbar(outer, orient="vertical", command=lcanvas.yview)
        lcanvas.configure(yscrollcommand=lsb.set)
        lsb.pack(side="right", fill="y")
        lcanvas.pack(side="left", fill="both", expand=True)
        left = tk.Frame(lcanvas, bg=BG)
        win = lcanvas.create_window((0, 0), window=left, anchor="nw")
        left.bind("<Configure>", lambda e: lcanvas.configure(scrollregion=lcanvas.bbox("all")))
        lcanvas.bind("<Configure>", lambda e: lcanvas.itemconfig(win, width=e.width))

        def wheel(e):
            if left.winfo_reqheight() <= lcanvas.winfo_height():
                return  # isi muat, tidak perlu scroll
            if e.num == 4:
                lcanvas.yview_scroll(-1, "units")
            elif e.num == 5:
                lcanvas.yview_scroll(1, "units")
            else:
                lcanvas.yview_scroll(int(-e.delta / 120) or (-1 if e.delta > 0 else 1), "units")

        def bind_wheel(_):
            outer.bind_all("<MouseWheel>", wheel)
            outer.bind_all("<Button-4>", wheel)
            outer.bind_all("<Button-5>", wheel)

        def unbind_wheel(_):
            outer.unbind_all("<MouseWheel>")
            outer.unbind_all("<Button-4>")
            outer.unbind_all("<Button-5>")

        outer.bind("<Enter>", bind_wheel)
        outer.bind("<Leave>", unbind_wheel)
        self.left_canvas = lcanvas

        # 1. set koin
        c1, i1 = card(left, "♥ 1. Koin Vending Machine", PINK)
        c1.pack(fill="x", pady=(0, 6))
        for idx, (name, _) in enumerate(COIN_SETS):
            tk.Radiobutton(i1, text=name, variable=self.var_set, value=idx, bg=CARD, fg=TEXT,
                           selectcolor=PINK_S, activebackground=CARD, font=FONT_S,
                           anchor="w", command=self._reset_rows).pack(fill="x")

        # 2. algoritma
        c2, i2 = card(left, "✿ 2. Pilih Algoritma", CYAN_D)
        c2.pack(fill="x", pady=(0, 6))
        for text, val in [("Iteratif (DP)", "iter"), ("Rekursif", "rec"),
                          ("Keduanya (bandingkan)", "both")]:
            tk.Radiobutton(i2, text=text, variable=self.var_algo, value=val, bg=CARD, fg=TEXT,
                           selectcolor=CYAN_S, activebackground=CARD, font=FONT,
                           anchor="w").pack(fill="x")

        # 3. hitung satu input
        c3, i3 = card(left, "★ 3. Hitung Satu Input Size", PINK)
        c3.pack(fill="x", pady=(0, 6))
        row = tk.Frame(i3, bg=CARD)
        row.pack(fill="x")
        tk.Label(row, text="n =", bg=CARD, fg=TEXT, font=FONT_B).pack(side="left")
        self._entry(row, self.var_n, 8).pack(side="left", padx=6)
        self.lbl_rp = tk.Label(row, text="", bg=CARD, fg=CYAN_D, font=FONT_S)
        self.lbl_rp.pack(side="left")
        self.var_n.trace_add("write", lambda *_: self._update_rp())
        self._update_rp()
        cute_button(i3, "Hitung ✧", self.on_single).pack(fill="x", pady=(8, 4))
        self.lbl_single = tk.Label(i3, text="", bg=PINK_XS, fg=TEXT, font=FONT_S,
                                   justify="left", anchor="w", padx=8, pady=6, wraplength=270)
        self.lbl_single.pack(fill="x")

        # 4. benchmark
        c4, i4 = card(left, "♡ 4. Benchmark Banyak Ukuran", CYAN_D)
        c4.pack(fill="x", pady=(0, 6))
        r2 = tk.Frame(i4, bg=CARD)
        r2.pack(fill="x")
        tk.Label(r2, text="n maks", bg=CARD, fg=TEXT, font=FONT).pack(side="left")
        self._entry(r2, self.var_max, 6).pack(side="left", padx=(4, 10))
        tk.Label(r2, text="step", bg=CARD, fg=TEXT, font=FONT).pack(side="left")
        self._entry(r2, self.var_step, 5).pack(side="left", padx=4)
        self.btn_bench = cute_button(i4, "Jalankan Benchmark ♡", self.on_bench,
                                     bg=CYAN_D, hover="#1999AC")
        self.btn_bench.pack(fill="x", pady=(8, 4))
        self.progress = ttk.Progressbar(i4, style="Pink.Horizontal.TProgressbar",
                                        mode="determinate")
        self.progress.pack(fill="x")
        tk.Label(i4, text=f"Rekursif dilewati bila > {REC_LIMIT:,} panggilan\n"
                          "(biar laptopmu nggak kepanasan ♥)".replace(",", "."),
                 bg=CARD, fg="#B06A92", font=FONT_S, justify="left").pack(anchor="w", pady=(6, 0))


    def _entry(self, parent, var, width):
        return tk.Entry(parent, textvariable=var, width=width, font=FONT, fg=TEXT,
                        bg=PINK_XS, relief="flat", justify="center",
                        highlightthickness=2, highlightbackground=PINK_S, highlightcolor=PINK)

    # ---------- panel kanan ----------
    def _right(self, body):
        right = tk.Frame(body, bg=BG)
        right.pack(side="left", fill="both", expand=True)

        tabs = tk.Frame(right, bg=BG)
        tabs.pack(fill="x")
        self.tab_btns = {}
        for key, label in [("table", "✿ Tabel Perbandingan"), ("chart", "★ Grafik Running Time")]:
            b = tk.Button(tabs, text=label, font=FONT_B, relief="flat", bd=0, cursor="hand2",
                          padx=16, pady=7, command=lambda k=key: self.show_tab(k))
            b.pack(side="left", padx=(0, 4))
            self.tab_btns[key] = b

        cute_button(tabs, "Simpan CSV ✿", self.on_csv, bg=PINK_D, hover=PINK).pack(side="right")

        self.stage = tk.Frame(right, bg=CARD, highlightbackground=PINK, highlightthickness=2)
        self.stage.pack(fill="both", expand=True)

        # tabel
        self.f_table = tk.Frame(self.stage, bg=CARD)
        cols = ("n", "ways", "iter", "rec", "calls", "ratio")
        heads = ("n (×Rp100)", "Jumlah cara", "Iteratif", "Rekursif", "Panggilan rekursi", "Rek / Itr")
        widths = (115, 130, 110, 110, 150, 100)
        self.tree = ttk.Treeview(self.f_table, columns=cols, show="headings", selectmode="browse")
        for c, h, w in zip(cols, heads, widths):
            self.tree.heading(c, text=h)
            self.tree.column(c, width=w, anchor="center")
        self.tree.tag_configure("odd", background=PINK_XS)
        self.tree.tag_configure("even", background=CARD)
        sb = ttk.Scrollbar(self.f_table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True, padx=(6, 0), pady=6)
        sb.pack(side="right", fill="y", pady=6)

        # grafik
        self.f_chart = tk.Frame(self.stage, bg=CARD)
        top = tk.Frame(self.f_chart, bg=CARD)
        top.pack(fill="x", padx=10, pady=(6, 0))
        tk.Checkbutton(top, text="Skala logaritmik (sumbu Y)", variable=self.var_log,
                       command=self.draw_chart, bg=CARD, fg=TEXT, selectcolor=PINK_S,
                       activebackground=CARD, font=FONT).pack(side="left")
        self.canvas = tk.Canvas(self.f_chart, bg=CARD, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=6, pady=6)
        self.canvas.bind("<Configure>", lambda e: self.draw_chart())

    def show_tab(self, key):
        for k, b in self.tab_btns.items():
            on = (k == key)
            b.config(bg=PINK if on else PINK_S, fg="white" if on else TEXT,
                     activebackground=PINK_D)
        self.f_table.pack_forget()
        self.f_chart.pack_forget()
        (self.f_table if key == "table" else self.f_chart).pack(fill="both", expand=True)
        if key == "chart":
            self.after(30, self.draw_chart)

    # ---------- aksi ----------
    def _coins(self):
        return COIN_SETS[self.var_set.get()][1]

    def _flags(self):
        a = self.var_algo.get()
        return a in ("iter", "both"), a in ("rec", "both")

    def _update_rp(self):
        try:
            self.lbl_rp.config(text=f"= Rp{int(self.var_n.get()) * 100:,}".replace(",", "."))
        except ValueError:
            self.lbl_rp.config(text="")

    def _reset_rows(self):
        self.rows = []
        self._refresh_table()
        self.draw_chart()

    def _say(self, msg):
        self.status.config(text=msg)

    def _parse(self, var, name, lo=1, hi=MAX_N):
        try:
            v = int(var.get())
            if not lo <= v <= hi:
                raise ValueError
            return v
        except ValueError:
            messagebox.showwarning("Ups ♡", f"{name} harus bilangan bulat {lo}-{hi}.")
            return None

    def on_single(self):
        if self.busy:
            return
        n = self._parse(self.var_n, "n", lo=0)
        if n is None:
            return
        do_i, do_r = self._flags()
        self._say("✿ Menghitung...")
        self.update_idletasks()
        self._run_in_thread(lambda: [run_case(self._coins(), n, do_i, do_r)], single=True)

    def on_bench(self):
        if self.busy:
            return
        mx = self._parse(self.var_max, "n maks")
        st = self._parse(self.var_step, "step")
        if mx is None or st is None:
            return
        sizes = [1] + list(range(st, mx + 1, st))
        do_i, do_r = self._flags()
        coins = self._coins()
        self.rows = []
        self._refresh_table()
        self.progress.config(maximum=len(sizes), value=0)
        self.show_tab("table")
        self._say("♡ Benchmark berjalan... sabar ya cantik ♡")
        self._run_in_thread(lambda: sizes, single=False, coins=coins, flags=(do_i, do_r))

    def _run_in_thread(self, producer, single, coins=None, flags=None):
        self.busy = True
        self.btn_bench.config(state="disabled")

        def work():
            try:
                if single:
                    for r in producer():
                        self.q.put(("single", r))
                else:
                    for n in producer():
                        self.q.put(("row", run_case(coins, n, *flags)))
                self.q.put(("done", single))
            except Exception as e:  # tampilkan error di UI
                self.q.put(("error", repr(e)))

        try:
            threading.stack_size(256 * 1024 * 1024)
        except (ValueError, RuntimeError):
            pass
        threading.Thread(target=work, daemon=True).start()
        try:
            threading.stack_size(0)
        except (ValueError, RuntimeError):
            pass

    def _poll(self):
        try:
            while True:
                kind, data = self.q.get_nowait()
                if kind == "row":
                    self.rows.append(data)
                    self._add_row(data, len(self.rows))
                    self.progress["value"] = len(self.rows)
                elif kind == "single":
                    self._show_single(data)
                elif kind == "done":
                    self.busy = False
                    self.btn_bench.config(state="normal")
                    if not data:
                        self._say(f"✧ Selesai! {len(self.rows)} ukuran input diuji. "
                                  "Lihat tab Grafik ya ★")
                        self.draw_chart()
                elif kind == "error":
                    self.busy = False
                    self.btn_bench.config(state="normal")
                    messagebox.showerror("Error", data)
        except queue.Empty:
            pass
        self.after(60, self._poll)

    def _show_single(self, r):
        lines = [f"n = {r['n']}  (Rp{r['n'] * 100:,})".replace(",", ".")]
        if r["ways"] is not None:
            lines.append(f"Jumlah cara : {r['ways']:,}".replace(",", "."))
        if r["iter_ns"] is not None:
            lines.append(f"Iteratif    : {fmt_time(r['iter_ns'])}")
        if r["rec_ns"] is not None:
            lines.append(f"Rekursif    : {fmt_time(r['rec_ns'])} ({r['rec_calls']:,} panggilan)"
                         .replace(",", "."))
        elif r["skipped"]:
            lines.append("Rekursif    : dilewati (terlalu berat)")
        if not r["match"]:
            lines.append("!! hasil iteratif ≠ rekursif")
        self.lbl_single.config(text="\n".join(lines))
        self._say("✧ Selesai menghitung ♡")

    # ---------- tabel ----------
    def _add_row(self, r, idx):
        ratio = "-"
        if r["iter_ns"] and r["rec_ns"]:
            ratio = f"{r['rec_ns'] / r['iter_ns']:,.1f}×".replace(",", ".")
        rec = "dilewati ♡" if r["skipped"] else fmt_time(r["rec_ns"])
        calls = "-" if r["rec_calls"] is None else f"{r['rec_calls']:,}".replace(",", ".")
        ways = "-" if r["ways"] is None else f"{r['ways']:,}".replace(",", ".")
        self.tree.insert("", "end", values=(r["n"], ways, fmt_time(r["iter_ns"]), rec, calls, ratio),
                         tags=("odd" if idx % 2 else "even",))
        self.tree.yview_moveto(1)

    def _refresh_table(self):
        self.tree.delete(*self.tree.get_children())
        for i, r in enumerate(self.rows, 1):
            self._add_row(r, i)

    # ---------- grafik ----------
    def draw_chart(self):
        c = self.canvas
        c.delete("all")
        w, h = c.winfo_width(), c.winfo_height()
        if w < 200 or h < 150:
            return
        L, R, T, B = 90, 30, 58, 58
        c.create_text(w / 2, 20, text="♡ Running Time: Iteratif vs Rekursif ♡",
                      fill=PINK_D, font=("Comic Sans MS", 14, "bold"))
        it = [(r["n"], r["iter_ns"]) for r in self.rows if r["iter_ns"]]
        rc = [(r["n"], r["rec_ns"]) for r in self.rows if r["rec_ns"]]
        allp = it + rc
        if not allp:
            c.create_text(w / 2, h / 2, fill="#B06A92", font=FONT,
                          text="Belum ada data  ✿\nJalankan benchmark dulu ya ♡", justify="center")
            return
        xmax = max(p[0] for p in allp) or 1
        ys = [p[1] for p in allp]
        log = self.var_log.get()
        if log:
            y0 = 10 ** math.floor(math.log10(min(ys)))
            y1 = 10 ** math.ceil(math.log10(max(ys)))
            if y1 <= y0:
                y1 = y0 * 10
            ty = lambda v: (math.log10(v) - math.log10(y0)) / (math.log10(y1) - math.log10(y0))
            ticks = [10 ** e for e in range(int(math.log10(y0)), int(math.log10(y1)) + 1)]
        else:
            y0, y1 = 0, max(ys) * 1.08
            ty = lambda v: (v - y0) / (y1 - y0)
            ticks = [y1 * i / 5 for i in range(6)]
        px = lambda n: L + (w - L - R) * n / xmax
        py = lambda v: h - B - (h - T - B) * ty(v)

        c.create_rectangle(L, T, w - R, h - B, fill=PINK_XS, outline=PINK_S, width=2)
        for t in ticks:
            y = py(t)
            c.create_line(L, y, w - R, y, fill=PINK_S, dash=(3, 3))
            c.create_text(L - 8, y, text=fmt_time(t), anchor="e", fill=TEXT, font=FONT_S)
        for i in range(6):
            n = xmax * i / 5
            x = px(n)
            c.create_line(x, T, x, h - B, fill=PINK_S, dash=(3, 3))
            c.create_text(x, h - B + 14, text=f"{n:.0f}", fill=TEXT, font=FONT_S)
        c.create_text((L + w - R) / 2, h - 14, text="Input size n (×Rp100)", fill=TEXT, font=FONT_B)

        def series(pts, color, dark):
            if not pts:
                return
            xy = [v for n, t in pts for v in (px(n), py(t))]
            if len(pts) > 1:
                c.create_line(*xy, fill=color, width=3, smooth=False)
            for n, t in pts:
                x, y = px(n), py(t)
                c.create_oval(x - 5, y - 5, x + 5, y + 5, fill="white", outline=dark, width=3)

        series(rc, PINK, PINK_D)
        series(it, CYAN, CYAN_D)

        # legenda
        lx = L + 14
        for label, col, dark in [("Rekursif", PINK, PINK_D), ("Iteratif (DP)", CYAN, CYAN_D)]:
            c.create_oval(lx, T + 12, lx + 12, T + 24, fill="white", outline=dark, width=3)
            c.create_text(lx + 18, T + 18, text=label, anchor="w", fill=TEXT, font=FONT_B)
            lx += 140

    # ---------- CSV ----------
    def on_csv(self):
        if not self.rows:
            messagebox.showinfo("Belum ada data ♡", "Jalankan benchmark dulu ya!")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv", initialfile="hasil.csv",
                                            filetypes=[("CSV", "*.csv")])
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8") as f:
            wr = csv.writer(f)
            wr.writerow(["n", "ways", "iter_ns", "rec_ns", "rec_calls"])
            for r in self.rows:
                wr.writerow([r["n"], r["ways"], r["iter_ns"], r["rec_ns"], r["rec_calls"]])
        self._say(f"✿ Tersimpan: {path}")


if __name__ == "__main__":
    App().mainloop()