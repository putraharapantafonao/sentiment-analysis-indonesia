
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Membaca dataset
data = pd.read_csv("dataset/reviews_clean.csv")

# 2. Memastikan dataset tidak kosong
data = data.dropna(subset=["sentimen"])
data["stemming"] = data["stemming"].fillna("")

if len(data) < 6:
    raise ValueError("Dataset terlalu sedikit untuk training.")

# 3. Mengambil fitur dan label
X = data["stemming"]
y = data["sentimen"].str.lower().str.strip()

# 4. Memastikan terdapat tiga kelas sentimen
kelas = {"positif", "negatif", "netral"}

if set(y.unique()) != kelas:
    raise ValueError("Dataset harus memiliki label positif, negatif, dan netral.")

if y.value_counts().min() < 2:
    raise ValueError("Setiap kelas minimal harus memiliki 2 data.")

# 5. Membagi data training dan testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.33,
    random_state=42,
    stratify=y
)

print("Jumlah data training:", len(X_train))
print("Jumlah data testing:", len(X_test))

# 6. Membuat pipeline TF-IDF dan Logistic Regression
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# 7. Melatih model
print("\nSedang melatih model...")
model.fit(X_train, y_train)

# 8. Melakukan prediksi
y_pred = model.predict(X_test)

# 9. Evaluasi model
print("\n=== HASIL EVALUASI MODEL ===")

akurasi = accuracy_score(y_test, y_pred)

print(f"Akurasi: {akurasi:.2%}")

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    labels=["negatif", "netral", "positif"],
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    y_pred,
    labels=["negatif", "netral", "positif"]
))

# 10. Membuat folder models otomatis
os.makedirs("models", exist_ok=True)

# 11. Menyimpan model
joblib.dump(model, "models/sentiment_model.pkl")

print("\n================================")
print("TRAINING BERHASIL!")
print("Model berhasil disimpan.")
print("Lokasi: models/sentiment_model.pkl")
print("================================")
