<!-- ===== MULAI HARI 1 (Jum, 1 Jan) ===== -->
# Rumus dan Algoritma Integrasi Numerik

Catatan notasi: hasil luas ditulis I , nomor titik ditulis r.

## 1. Algoritma Trapesium

Sumber: Materi dosen

**Gagasan:** Tiap pias dihampiri garis lurus.

**Rumus:** I = h/2 (f0 + 2f1 + ... + 2f(n-1) + fn), galat O(h^2)

### Langkah 1: Pahami soal
- **Lakukan:** Tentukan f(x), batas bawah a, batas atas b, dan jumlah pias n.
- **Alasan:** Empat data ini adalah masukan algoritma.
- **Contoh:** f(x) = e^x, a = 1.8, b = 3.4, n = 8.

### Langkah 2: Periksa syarat
- **Lakukan:** Pastikan b > a dan n >= 1.
- **Alasan:** Tiap pias dihampiri garis lurus. Kalau syarat dilanggar, rumusnya tidak bisa dipakai.
- **Contoh:** 3.4 > 1.8 dan n = 8, jadi syarat terpenuhi.

### Langkah 3: Hitung lebar pias
- **Lakukan:** h = (b - a) / n
- **Alasan:** h adalah jarak antar titik, atau lebar tiap pias.
- **Contoh:** h = (3.4 - 1.8) / 8 = 0.2000

### Langkah 4: Tentukan titik x
- **Lakukan:** x_r = a + r . h, untuk r = 0 sampai 8.
- **Alasan:** Di titik-titik inilah tinggi kurva diukur.
- **Contoh:** 1.8000, 2.0000, 2.2000, 2.4000, 2.6000, 2.8000, 3.0000, 3.2000, 3.4000

### Langkah 5: Hitung nilai f(x)
- **Lakukan:** Masukkan tiap x ke dalam fungsi.
- **Alasan:** Nilai f(x) adalah tinggi kurva di titik itu.
- **Contoh:** Lihat kolom f(x) pada tabel di Langkah 6.

### Langkah 6: Beri bobot
- **Lakukan:** Bobot berurutan: 1, 2, 2, 2, 2, 2, 2, 2, 1.
- **Alasan:** Titik dalam dipakai oleh dua trapesium (kiri dan kanannya), sehingga bobotnya 2. Titik ujung hanya dipakai satu trapesium, bobotnya 1.
- **Contoh:** 

| r | x | f(x) | bobot | bobot × f(x) |
|---|---|---|---|---|
| 0 | 1.8000 | 6.0496 | 1 | 6.0496 |
| 1 | 2.0000 | 7.3891 | 2 | 14.7781 |
| 2 | 2.2000 | 9.0250 | 2 | 18.0500 |
| 3 | 2.4000 | 11.0232 | 2 | 22.0464 |
| 4 | 2.6000 | 13.4637 | 2 | 26.9275 |
| 5 | 2.8000 | 16.4446 | 2 | 32.8893 |
| 6 | 3.0000 | 20.0855 | 2 | 40.1711 |
| 7 | 3.2000 | 24.5325 | 2 | 49.0651 |
| 8 | 3.4000 | 29.9641 | 1 | 29.9641 |


### Langkah 7: Jumlahkan
- **Lakukan:** Jumlahkan seluruh kolom bobot × f(x).
- **Alasan:** Ini sama dengan isi variabel sigma pada program.
- **Contoh:** sigma = 239.9411

### Langkah 8: Kalikan dengan pengali
- **Lakukan:** I = h/2 × sigma
- **Alasan:** Perkalian ini mengubah jumlah tinggi menjadi luas.
- **Contoh:** I = 0.1000 × 239.9411 = **23.9941**

### Langkah 9: Periksa galat
- **Lakukan:** Galat = nilai sejati - I
- **Alasan:** Makin kecil nilai mutlak galat, makin teliti hasilnya.
- **Contoh:** 23.9145 - 23.9941 = -0.0797

### Kode Python
```python
def metode(f, a, b, n):
    h = (b - a) / n
    sigma = f(a) + f(b)
    for r in range(1, n):
        sigma += 2 * f(a + r * h)
    return sigma * h / 2
```

### Rumus galat
E = -(b - a) h^2 f''(t) / 12

### Hati-hati
Lupa mengalikan titik dalam dengan 2. Titik ujung (f0 dan fn) hanya dihitung sekali.

---

## 2. Algoritma Simpson 1/3

Sumber: Materi dosen

**Gagasan:** Tiap dua pias dihampiri parabola.

**Rumus:** I = h/3 (f0 + 4f1 + 2f2 + ... + 4f(n-1) + fn), galat O(h^4)

### Langkah 1: Pahami soal
- **Lakukan:** Tentukan f(x), batas bawah a, batas atas b, dan jumlah pias n.
- **Alasan:** Empat data ini adalah masukan algoritma.
- **Contoh:** f(x) = e^x, a = 1.8, b = 3.4, n = 8.

### Langkah 2: Periksa syarat
- **Lakukan:** Pastikan b > a dan n harus genap.
- **Alasan:** Tiap dua pias dihampiri parabola. Kalau syarat dilanggar, rumusnya tidak bisa dipakai.
- **Contoh:** 3.4 > 1.8 dan n = 8, jadi syarat terpenuhi.

### Langkah 3: Hitung lebar pias
- **Lakukan:** h = (b - a) / n
- **Alasan:** h adalah jarak antar titik, atau lebar tiap pias.
- **Contoh:** h = (3.4 - 1.8) / 8 = 0.2000

### Langkah 4: Tentukan titik x
- **Lakukan:** x_r = a + r . h, untuk r = 0 sampai 8.
- **Alasan:** Di titik-titik inilah tinggi kurva diukur.
- **Contoh:** 1.8000, 2.0000, 2.2000, 2.4000, 2.6000, 2.8000, 3.0000, 3.2000, 3.4000

### Langkah 5: Hitung nilai f(x)
- **Lakukan:** Masukkan tiap x ke dalam fungsi.
- **Alasan:** Nilai f(x) adalah tinggi kurva di titik itu.
- **Contoh:** Lihat kolom f(x) pada tabel di Langkah 6.

### Langkah 6: Beri bobot
- **Lakukan:** Bobot berurutan: 1, 4, 2, 4, 2, 4, 2, 4, 1.
- **Alasan:** Bobot berasal dari parabola 1-4-1 tiap dua pias. Titik sambungan dua parabola dipakai dua kali, sehingga bobotnya 1 + 1 = 2.
- **Contoh:** 

| r | x | f(x) | bobot | bobot × f(x) |
|---|---|---|---|---|
| 0 | 1.8000 | 6.0496 | 1 | 6.0496 |
| 1 | 2.0000 | 7.3891 | 4 | 29.5562 |
| 2 | 2.2000 | 9.0250 | 2 | 18.0500 |
| 3 | 2.4000 | 11.0232 | 4 | 44.0927 |
| 4 | 2.6000 | 13.4637 | 2 | 26.9275 |
| 5 | 2.8000 | 16.4446 | 4 | 65.7786 |
| 6 | 3.0000 | 20.0855 | 2 | 40.1711 |
| 7 | 3.2000 | 24.5325 | 4 | 98.1301 |
| 8 | 3.4000 | 29.9641 | 1 | 29.9641 |


### Langkah 7: Jumlahkan
- **Lakukan:** Jumlahkan seluruh kolom bobot × f(x).
- **Alasan:** Ini sama dengan isi variabel sigma pada program.
- **Contoh:** sigma = 358.7200

### Langkah 8: Kalikan dengan pengali
- **Lakukan:** I = h/3 × sigma
- **Alasan:** Perkalian ini mengubah jumlah tinggi menjadi luas.
- **Contoh:** I = 0.0667 × 358.7200 = **23.9147**

### Langkah 9: Periksa galat
- **Lakukan:** Galat = nilai sejati - I
- **Alasan:** Makin kecil nilai mutlak galat, makin teliti hasilnya.
- **Contoh:** 23.9145 - 23.9147 = -0.0002

### Kode Python
```python
def metode(f, a, b, n):
    if n % 2 != 0:
        raise ValueError("n harus genap")
    h = (b - a) / n
    sigma = f(a) + f(b)
    for r in range(1, n):
        sigma += (4 if r % 2 == 1 else 2) * f(a + r * h)
    return sigma * h / 3
```

### Rumus galat
E = -(b - a) h^4 f''''(t) / 180

### Hati-hati
Memakai n ganjil, atau menukar bobot 4 (r ganjil) dengan 2 (r genap).
