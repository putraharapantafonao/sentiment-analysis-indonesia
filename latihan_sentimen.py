# 1. Daftar komentar (minimal 5 komentar)
daftar_komentar = [
    "Pelayanannya sangat bagus dan ramah sekali!",
    "Pengiriman sangat lambat, barang datang rusak.",
    "Produk sesuai dengan deskripsi di foto.",
    "Kualitasnya mantap, saya sangat puas belanja di sini.",
    "Aplikasi sering error dan mengecewakan.",
    "Biasa saja, standar seperti toko pada umumnya."
]

# Kata kunci sederhana untuk klasifikasi
kata_positif = ["bagus", "ramah", "mantap", "puas", "suka", "keren"]
kata_negatif = ["lambat", "rusak", "error", "mengecewakan", "buruk", "jelek"]

print("=== DAFTAR SEMUA KOMENTAR ===")
# 2. Menampilkan semua komentar menggunakan perulangan for
for i, komentar in enumerate(daftar_komentar, start=1):
    print(f"{i}. {komentar}")

print("\n=== HASIL KLASIFIKASI KOMENTAR ===")
# 3 & 4. Mengklasifikasikan dan menampilkan hasil setiap komentar
for i, komentar in enumerate(daftar_komentar, start=1):
    komentar_kecil = komentar.lower()
    
    if any(kata in komentar_kecil for kata in kata_positif):
        kategori = "Positif"
    elif any(kata in komentar_kecil for kata in kata_negatif):
        kategori = "Negatif"
    else:
        kategori = "Netral"
        
    print(f"{i}. \"{komentar}\" -> Kategori: {kategori}")
