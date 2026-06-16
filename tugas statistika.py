import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# =========================
# BACA DATA
# =========================

df = pd.read_csv(
    "curah_hujan_palu.csv"
)

print(df.head())

# =========================
# X DAN Y
# =========================

X = df[['Tahun', 'Bulan']]

y = df['Curah_Hujan']

# =========================
# SPLIT DATA
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =========================
# REGRESI LINEAR
# =========================

lr = LinearRegression()

lr.fit(
    X_train,
    y_train
)

pred_lr = lr.predict(
    X_test
)

# =========================
# RANDOM FOREST
# =========================

rf = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

rf.fit(
    X_train,
    y_train
)

pred_rf = rf.predict(
    X_test
)

# =========================
# HASIL
# =========================

print("\nREGRESI")

print(
    "MAE:",
    mean_absolute_error(
        y_test,
        pred_lr
    )
)

print(
    "MSE:",
    mean_squared_error(
        y_test,
        pred_lr
    )
)

print(
    "R2:",
    r2_score(
        y_test,
        pred_lr
    )
)

print("\nRANDOM FOREST")

print(
    "MAE:",
    mean_absolute_error(
        y_test,
        pred_rf
    )
)

print(
    "MSE:",
    mean_squared_error(
        y_test,
        pred_rf
    )
)

print(
    "R2:",
    r2_score(
        y_test,
        pred_rf
    )
)

# =========================
# PREDIKSI BARU
# =========================

baru = pd.DataFrame(
    [[2025, 1]],
    columns=['Tahun', 'Bulan']
)

print(
    "\nPrediksi Januari 2025"
)

print(
    "Regresi:",
    lr.predict(baru)
)

print(
    "Random Forest:",
    rf.predict(baru)
)

# =========================
# GRAFIK
# =========================

plt.figure(figsize=(10,5))

plt.plot(
    y_test.values,
    label="Data Asli"
)

plt.plot(
    pred_lr,
    label="Regresi"
)

plt.plot(
    pred_rf,
    label="Random Forest"
)

plt.title(
    "Prediksi Curah Hujan Kota Palu"
)

plt.xlabel("Data Uji")

plt.ylabel(
    "Curah Hujan (mm)"
)

plt.legend()

plt.show()