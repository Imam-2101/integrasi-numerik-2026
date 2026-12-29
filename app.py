# Tugas 2: Integrasi Numerik (segiempat dan trapesium)
# Acuan: Rinaldi Munir, "Integrasi Numerik (Bag. 1)", IF4058 ITB
import ast

import numpy as np
import pandas as pd
import streamlit as st

# --- Fungsi bantu: membaca f(x) dengan aman (tanpa eval) ---
FUNGSI = {"sin": np.sin, "cos": np.cos, "tan": np.tan,
          "exp": np.exp, "ln": np.log, "sqrt": np.sqrt}
KONSTANTA = {"pi": np.pi, "e": np.e}
OPERATOR = {ast.Add: np.add, ast.Sub: np.subtract, ast.Mult: np.multiply,
            ast.Div: np.divide, ast.Pow: np.power, ast.USub: np.negative}


def hitung_f(teks, x):
    """Menghitung nilai f(x); hanya operasi matematika yang diizinkan."""
    def telusuri(s):
        if isinstance(s, ast.Constant) and type(s.value) in (int, float):
            return float(s.value)
        if isinstance(s, ast.Name) and s.id == "x":
            return x
        if isinstance(s, ast.Name) and s.id in KONSTANTA:
            return KONSTANTA[s.id]
        if isinstance(s, ast.BinOp) and type(s.op) in OPERATOR:
            return OPERATOR[type(s.op)](telusuri(s.left), telusuri(s.right))
        if isinstance(s, ast.UnaryOp) and type(s.op) in OPERATOR:
            return OPERATOR[type(s.op)](telusuri(s.operand))
        if (isinstance(s, ast.Call) and isinstance(s.func, ast.Name)
                and s.func.id in FUNGSI and len(s.args) == 1):
            return FUNGSI[s.func.id](telusuri(s.args[0]))
        raise ValueError("ada bagian yang tidak didukung")

    pohon = ast.parse(teks.replace("^", "**"), mode="eval").body
    return telusuri(pohon) * np.ones_like(x)


# --- Algoritma metode (sama dengan Algoritma.md) ---
def segiempat_kiri(f, h, n):
    sigma = 0
    for r in range(0, n):            # r = 0 sampai n-1
        sigma = sigma + f[r]
    return h * sigma


def segiempat_kanan(f, h, n):
    sigma = 0
    for r in range(1, n + 1):        # r = 1 sampai n
        sigma = sigma + f[r]
    return h * sigma


def trapesium(f, h, n):
    sigma = f[0] + f[n]              # 1. sigma = f0 + fn
    for r in range(1, n):            # 2. r = 1 sampai n-1
        sigma = sigma + 2 * f[r]
    return sigma * h / 2             # 3. I = sigma . h / 2


# Langkah 1: Mulai
st.title("Integrasi Numerik")
st.write("Metode segiempat dan trapesium")

# Langkah 2: Bentuk fungsi. Tahap ini eksplisit dulu (tabel menyusul di hari 4)

# Langkah 3: Baca masukan, pastikan b > a dan n >= 1
teks = st.text_input("f(x)", "exp(x)")
a = st.number_input("Batas bawah a", value=1.8)
b = st.number_input("Batas atas b", value=3.4)
n = int(st.number_input("Jumlah pias n", min_value=1, max_value=10000, value=8))
if b <= a:
    st.error("Batas atas b harus lebih besar dari a.")
    st.stop()

# Langkah 4: Hitung lebar pias
h = (b - a) / n

# Langkah 5: x_r = a + r.h dan f_r = f(x_r), untuk r = 0, 1, ..., n
x = np.array([a + r * h for r in range(n + 1)])
try:
    f = hitung_f(teks, x)
except Exception as galat:
    st.error(f"f(x) tidak bisa dihitung: {galat}")
    st.stop()

# Langkah 6: Berhenti jika ada f_r yang tidak terdefinisi
if not np.all(np.isfinite(f)):
    st.error("f(x) tidak terdefinisi pada sebagian titik.")
    st.stop()

# Langkah 7: Hitung I dengan setiap metode
hasil = {
    "Segiempat kiri": segiempat_kiri(f, h, n),
    "Segiempat kanan": segiempat_kanan(f, h, n),
    "Trapesium": trapesium(f, h, n),
}

# Langkah 8: Nilai acuan I* (Simpson 1/3, n = 100000) dan galat E = I* - I
m = 100000
fr = hitung_f(teks, np.linspace(a, b, m + 1))
acuan = (b - a) / m / 3 * (fr[0] + 4 * fr[1:-1:2].sum()
                           + 2 * fr[2:-1:2].sum() + fr[-1])

# Langkah 9: Tampilkan hasil (grafik pias menyusul di hari 4)
st.subheader("Hasil")
st.write(f"h = {h:.6g}, nilai acuan I* = {acuan:.6f}")
st.table(pd.DataFrame({
    "Metode": list(hasil),
    "Hasil I": [f"{v:.6f}" for v in hasil.values()],
    "Galat E = I* - I": [f"{acuan - v:.6f}" for v in hasil.values()],
}))
st.subheader("Tabel titik")
st.dataframe(pd.DataFrame({"r": range(n + 1), "x_r": x, "f_r": f}), hide_index=True)
# Langkah 10: Selesai
