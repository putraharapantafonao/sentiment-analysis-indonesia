# Data komentar
komentar = [
    "Aplikasi ini sangat bagus",
    "Pelayanannya sangat buruk",
    "Aplikasi ini biasa saja",
    "Saya sangat puas"
]

# Menampilkan hasil
for data in komentar:

    print("Komentar:", data)

    if "bagus" in data or "puas" in data:
        print("Sentimen: Positif")

    elif "buruk" in data:
        print("Sentimen: Negatif")

    else:
        print("Sentimen: Netral")

    print("-------------------")