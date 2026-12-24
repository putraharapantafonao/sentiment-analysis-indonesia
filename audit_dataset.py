
import pandas as pd

# Membaca dataset
data = pd.read_csv("dataset/reviews.csv")

print("=== AUDIT DATASET ===")

# Jumlah data
print("\nJumlah data:", len(data))

# Memeriksa data kosong
print("\nData kosong:")
print(data.isnull().sum())

# Memeriksa data duplikat
print("\nData duplikat:", data.duplicated(
    subset=["komentar"]
).sum())

# Distribusi sentimen
print("\nDistribusi sentimen:")
print(data["sentimen"].value_counts())

# Persentase sentimen
print("\nPersentase sentimen:")
print(
    data["sentimen"].value_counts(
        normalize=True
    ) * 100
)

# Statistik panjang komentar
print("\nPanjang komentar:")
print(data["komentar"].astype(str).str.len().describe())

print("\nAudit selesai!")
