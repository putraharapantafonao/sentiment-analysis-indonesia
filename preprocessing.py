
import pandas as pd
import re
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# Membaca dataset
data = pd.read_csv("dataset/reviews.csv")

# Membuat stemmer
factory = StemmerFactory()
stemmer = factory.create_stemmer()

# Mengambil daftar stopword
stop_factory = StopWordRemoverFactory()
stopwords = set(stop_factory.get_stop_words())

# Mempertahankan kata negasi
negasi = {"tidak", "bukan", "belum", "jangan", "kurang"}
stopwords = stopwords - negasi


# 1. Cleaning dan Case Folding
def cleaning(teks):
    teks = teks.lower()
    teks = re.sub(r"http\S+|www\.\S+", "", teks)
    teks = re.sub(r"[^a-zA-Z\s]", " ", teks)
    teks = re.sub(r"\s+", " ", teks).strip()
    return teks


# 2. Tokenizing
def tokenizing(teks):
    return teks.split()


# 3. Stopword Removal
def remove_stopwords(tokens):
    return [kata for kata in tokens if kata not in stopwords]


# 4. Stemming
def stemming(tokens):
    teks = " ".join(tokens)
    return stemmer.stem(teks)


# Menjalankan preprocessing
data["cleaning"] = data["komentar"].apply(cleaning)

data["tokenizing"] = data["cleaning"].apply(tokenizing)

data["stopword_removal"] = data["tokenizing"].apply(
    remove_stopwords
)

data["stemming"] = data["stopword_removal"].apply(
    stemming
)

# Menampilkan hasil
print("=== HASIL TEXT PREPROCESSING ===")

for i, row in data.iterrows():
    print("\nKomentar:", row["komentar"])
    print("Cleaning:", row["cleaning"])
    print("Tokenizing:", row["tokenizing"])
    print("Stopword:", row["stopword_removal"])
    print("Stemming:", row["stemming"])

# Menyimpan hasil preprocessing
data.to_csv(
    "dataset/reviews_clean.csv",
    index=False
)

print("\nPreprocessing berhasil!")
print("Dataset bersih disimpan di dataset/reviews_clean.csv")
