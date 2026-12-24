import pandas as pd

# Membaca dataset
data = pd.read_csv("dataset/reviews.csv")

# Menampilkan seluruh data
print(data)

# Menampilkan jumlah data
print("Jumlah data:", len(data))

# Menampilkan informasi dataset
print(data.info())

# Menghitung jumlah setiap sentimen
print(data["sentimen"].value_counts())