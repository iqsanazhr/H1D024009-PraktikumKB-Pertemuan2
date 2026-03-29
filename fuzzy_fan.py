import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Menyiapkan Variabel Masukan (Antecedent) dan Keluaran (Consequent)
# Rentang suhu: 0-40 derajat Celsius
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
# Rentang kelembapan: 0-100 persen
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
# Rentang kecepatan kipas: 0-100
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# 2. Definisikan Himpunan Fuzzy (Membership Functions)
# Himpunan untuk Suhu
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['Panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Himpunan untuk Kelembapan
kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 40])
kelembapan['Lembap'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['Basah'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Himpunan untuk Kecepatan Kipas
kecepatan['Lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 40])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['Cepat'] = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# 3. Definisikan Aturan Fuzzy (IF-THEN)
aturan1 = ctrl.Rule(suhu['Dingin'], kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Normal'] & kelembapan['Lembap'], kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Basah'], kecepatan['Cepat'])

# 4. Membuat Sistem Kontrol dan Simulasi
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)

# 5. Pengujian dengan Nilai Input dari Pengguna
try:
    print("--- Input Data Lingkungan ---")
    val_suhu = float(input("Masukkan Suhu (0-40 °C): "))
    val_kelembapan = float(input("Masukkan Kelembapan (0-100 %): "))

    # Validasi Range
    if not (0 <= val_suhu <= 40):
        print("Peringatan: Suhu harus di antara 0 dan 40!")
    elif not (0 <= val_kelembapan <= 100):
        print("Peringatan: Kelembapan harus di antara 0 dan 100!")
    else:
        # Masukkan variabel ke simulasi
        system.input['suhu'] = val_suhu
        system.input['kelembapan'] = val_kelembapan

        # Hitung output
        system.compute()

        # Tampilkan hasil
        print("\n--- Hasil Simulasi ---")
        print(f"Input Suhu: {val_suhu} °C")
        print(f"Input Kelembapan: {val_kelembapan} %")
        print(f"Hasil Kecepatan Kipas: {system.output['kecepatan']:.2f}")

except ValueError:
    print("Error: Input harus berupa angka!")

# Visualisasi (Dapat dijalankan jika lingkungan mendukung grafis)
suhu.view()
kelembapan.view()
kecepatan.view(sim=system)
import matplotlib.pyplot as plt
plt.show()