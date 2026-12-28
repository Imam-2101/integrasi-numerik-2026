# Aplikasi Penyelesaian Integrasi Numerik

Menghitung I = ∫ f(x) dx dari a sampai b.

## Algoritma utama

**Masukan:** f(x) beserta a, b, n; atau tabel (x, f(x)) berjarak sama.
**Keluaran:** hampiran I, galat (untuk fungsi eksplisit), dan grafik pias.

1. Mulai.
2. Pilih bentuk fungsi: eksplisit atau tabel.
3. Baca masukan.
   - Eksplisit: baca f(x), a, b, n. Pastikan b > a dan n ≥ 1.
   - Tabel: baca titik, urutkan menurut x, pastikan jarak antar x sama. n = jumlah titik - 1.
4. Hitung h = (b - a) / n.
5. Untuk r = 0, 1, ..., n: x_r = a + r·h dan f_r = f(x_r).
6. Jika ada f_r yang tidak terdefinisi, tampilkan pesan kesalahan lalu berhenti.
7. Hitung I dengan setiap metode yang syaratnya terpenuhi.
8. Jika fungsi eksplisit, hitung nilai acuan I* (Simpson 1/3, n = 100000), lalu galat E = I* - I.
9. Tampilkan tabel hasil dan grafik pias.
10. Selesai.

## Algoritma tiap metode

### Segiempat
1. Kiri: I = h · (f_0 + f_1 + ... + f_(n-1))
2. Kanan: I = h · (f_1 + f_2 + ... + f_n)

### Trapesium
1. sigma = f_0 + f_n
2. Untuk r = 1 sampai n-1: sigma = sigma + 2·f_r
3. I = sigma · h / 2

### Titik tengah (hanya fungsi eksplisit)
1. sigma = 0
2. Untuk r = 0 sampai n-1: sigma = sigma + f(a + (r + 1/2)·h)
3. I = sigma · h

### Simpson 1/3 (n harus genap)
1. sigma = f_0 + f_n
2. Untuk r = 1 sampai n-1:
   - jika r ganjil: sigma = sigma + 4·f_r
   - jika r genap: sigma = sigma + 2·f_r
3. I = sigma · h / 3

### Simpson 3/8 (n harus kelipatan 3)
1. sigma = f_0 + f_n
2. Untuk r = 1 sampai n-1:
   - jika r kelipatan 3: sigma = sigma + 2·f_r
   - selain itu: sigma = sigma + 3·f_r
3. I = sigma · 3h / 8

## Orde galat gabungan

| Metode | Orde galat |
|---|---|
| Segiempat kiri/kanan | O(h) |
| Trapesium | O(h²) |
| Titik tengah | O(h²) |
| Simpson 1/3 | O(h⁴) |
| Simpson 3/8 | O(h⁴) |

## Menjalankan
    pip install -r requirements.txt
    streamlit run app.py

## Deploy ke Streamlit Community Cloud
1. Unggah app.py, requirements.txt, dan README.md ke repository GitHub.
2. Buka share.streamlit.io, masuk dengan "Continue with GitHub".
3. Klik "Create app", pilih repository, branch `main`, file `app.py`.
4. Klik "Deploy".

## Penjelasan rinci

### Gagasan dasar
Nilai integral tentu sama dengan luas daerah di bawah kurva y = f(x) dari x = a sampai x = b.
Komputer menghampiri luas itu dengan membaginya menjadi n pias selebar h, lalu menjumlahkan luas tiap pias.

| Simbol | Arti |
|---|---|
| a, b | batas bawah dan batas atas |
| n | jumlah pias (upaselang) |
| h | lebar pias, (b - a) / n |
| x_r | titik ke-r, a + r·h |
| f_r | nilai fungsi di x_r |

### Perbedaan tiap metode
- **Segiempat:** tiap pias berupa persegi panjang, tingginya nilai fungsi di ujung kiri atau kanan. Paling sederhana, paling kasar.
- **Trapesium:** kedua ujung pias dihubungkan garis lurus. Titik dalam dipakai dua pias, sehingga dikalikan 2.
- **Titik tengah:** tinggi persegi panjang diambil di tengah pias, sehingga kelebihan dan kekurangan luas sebagian saling menutupi.
- **Simpson 1/3:** tiap dua pias dihampiri satu parabola (3 titik), sehingga n harus genap. Bobotnya 1, 4, 2, 4, ..., 4, 1.
- **Simpson 3/8:** tiap tiga pias dihampiri polinom derajat 3 (4 titik), sehingga n harus kelipatan 3.

## Contoh: ∫ eˣ dx dari 1,8 sampai 3,4 dengan h = 0,2

**Langkah 1.** n = (3,4 - 1,8) / 0,2 = 8

**Langkah 2.** Buat tabel titik.

| r | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| x_r | 1,8 | 2,0 | 2,2 | 2,4 | 2,6 | 2,8 | 3,0 | 3,2 | 3,4 |
| f_r | 6,050 | 7,389 | 9,025 | 11,023 | 13,464 | 16,445 | 20,086 | 24,533 | 29,964 |

**Langkah 3.** Hitung tiap metode.

- Segiempat kiri: 0,2 × 108,015 = **21,603**
- Segiempat kanan: 0,2 × 131,929 = **26,386**
- Trapesium: (0,2 / 2) × (36,014 + 2 × 101,965) = **23,994**
- Titik tengah: 0,2 × 119,373 = **23,875** (memakai f di x = 1,9; 2,1; ...; 3,3)
- Simpson 1/3: (0,2 / 3) × (36,014 + 4 × 59,390 + 2 × 42,575) = **23,915**
- Simpson 3/8: tidak dapat dipakai, karena 8 bukan kelipatan 3

**Langkah 4.** Bandingkan dengan nilai sejati, e^3,4 - e^1,8 = 23,914.

| Metode | Hasil | Galat (sejati - hampiran) |
|---|---|---|
| Segiempat kiri | 21,603 | 2,311 |
| Segiempat kanan | 26,386 | -2,472 |
| Trapesium | 23,994 | -0,080 |
| Titik tengah | 23,875 | 0,039 |
| Simpson 1/3 | 23,915 | -0,001 |

**Kesimpulan:** Simpson 1/3 paling teliti pada contoh ini. Galat titik tengah sekitar setengah galat trapesium, dengan tanda berlawanan.
Angka di aplikasi bisa sedikit berbeda di desimal ketiga, karena tabel di atas sudah dibulatkan.
