
import joblib
import re

from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# Memuat model Machine Learning
model = joblib.load("models/sentiment_model.pkl")

# Membuat stemmer
factory = StemmerFactory()
stemmer = factory.create_stemmer()

# Membuat stopword remover
stop_factory = StopWordRemoverFactory()
stopwords = set(stop_factory.get_stop_words())

# Mempertahankan kata negasi
negasi = {"tidak", "bukan", "belum", "jangan", "kurang"}
stopwords = stopwords - negasi


# Fungsi preprocessing
def preprocessing(teks):
    teks = teks.lower()
    teks = re.sub(r"http\S+|www\.\S+", "", teks)
    teks = re.sub(r"[^a-zA-Z\s]", " ", teks)
    teks = re.sub(r"\s+", " ", teks).strip()

    tokens = teks.split()

    tokens = [
        kata for kata in tokens
        if kata not in stopwords
    ]

    teks = " ".join(tokens)

    teks = stemmer.stem(teks)

    return teks


# Fungsi prediksi
def predict_sentiment(teks):

    teks_bersih = preprocessing(teks)

    hasil = model.predict([teks_bersih])[0]

    probabilitas = model.predict_proba([teks_bersih])[0]

    confidence = max(probabilitas) * 100

    return hasil, confidence
