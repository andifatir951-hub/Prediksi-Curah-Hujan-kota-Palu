# 🌧️ Prediksi Curah Hujan Kota Palu

Proyek ini melakukan analisis dan prediksi **curah hujan bulanan Kota Palu** menggunakan pendekatan Machine Learning: **Linear Regression** dan **Random Forest Regressor**.

---

## 📁 Struktur File

```
📦 prediksi-curah-hujan-palu/
├── tugas_statistika.py        # Script utama
├── curah_hujan_palu.csv       # Dataset
└── README.md
```

---

## 📌 Studi Kasus

**Prediksi Curah Hujan Bulanan di Kota Palu**

Curah hujan merupakan salah satu parameter klimatologi yang penting untuk berbagai keperluan, seperti perencanaan pertanian, mitigasi bencana, dan pengelolaan sumber daya air. Proyek ini memprediksi curah hujan bulanan berdasarkan data historis tahun dan bulan.

---

## 📂 Dataset

- **Sumber**: Data Curah Hujan Kota Palu (`curah_hujan_palu.csv`)
- **Rentang Waktu**: Januari 2019 – Desember 2024
- **Total Data**: 72 baris (6 tahun × 12 bulan)

### Variabel Prediktor (X)
| Kolom | Keterangan |
|-------|-----------|
| `Tahun` | Tahun pengamatan (2019–2024) |
| `Bulan` | Bulan pengamatan (1–12) |

### Variabel Respons (Y)
| Kolom | Keterangan |
|-------|-----------|
| `Curah_Hujan` | Curah hujan bulanan (mm) |

---

## ⚙️ Metode

| Metode | Deskripsi |
|--------|-----------|
| **Linear Regression** | Model regresi linier untuk menangkap hubungan linear antara waktu dan curah hujan |
| **Random Forest Regressor** | Ensemble learning berbasis decision tree untuk menangkap pola musiman/non-linear |

Data dibagi menjadi 80% data training dan 20% data testing (`test_size=0.2`, `random_state=42`).

---

## 📈 Hasil Evaluasi Model

| Model | MAE | MSE | R² Score |
|-------|-----|-----|----------|
| Linear Regression | ~19.84 | ~993.08 | ~0.148 |
| Random Forest | ~4.94 | ~33.05 | ~0.972 |

> ✅ **Random Forest** jauh lebih unggul dibanding Linear Regression untuk dataset ini, karena mampu menangkap pola musiman curah hujan yang tidak linear.

---

## 🔮 Contoh Prediksi

Prediksi curah hujan **Januari 2025**:

| Model | Hasil Prediksi (mm) |
|-------|----------------------|
| Linear Regression | ~81.83 |
| Random Forest | ~68.45 |

---

## 📊 Visualisasi

Program menampilkan grafik perbandingan antara data aktual, hasil prediksi Linear Regression, dan hasil prediksi Random Forest pada data testing.

---

## 🚀 Cara Menjalankan

### 1. Clone repository
```bash
git clone https://github.com/username/prediksi-curah-hujan-palu.git
cd prediksi-curah-hujan-palu
```

### 2. Install dependencies
```bash
pip install pandas matplotlib scikit-learn
```

### 3. Jalankan script
```bash
python tugas_statistika.py
```

> ⚠️ Pastikan file `curah_hujan_palu.csv` berada di folder yang sama dengan `tugas_statistika.py`.

---

## 📦 Requirements

```
pandas
matplotlib
scikit-learn
```

Install semua sekaligus:
```bash
pip install pandas matplotlib scikit-learn
```

---

## 📝 Catatan

- Dataset memiliki 72 observasi (6 tahun × 12 bulan), tergolong data time-series sederhana
- Random Forest jauh lebih baik dibanding Linear Regression karena curah hujan memiliki pola musiman yang non-linear
- Prediksi hanya menggunakan variabel waktu (Tahun, Bulan), belum melibatkan faktor klimatologi lain (suhu, kelembaban, dll.)

---

## 👤 Penulis

> **Andi Mafaatihur Qadri**  
> Tugas Mata Kuliah — Statistika dan Probabilitas  
> Dataset: Curah Hujan Kota Palu 2019–2024
