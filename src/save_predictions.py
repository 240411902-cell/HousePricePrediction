import os
from dotenv import load_dotenv
import pandas as pd
import joblib
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split

# Veritabanı bağlantısı
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
# Verileri PostgreSQL'den al
query = """
SELECT id, overall_qual, living_area, bedrooms,
       full_bath, garage_cars, year_built, sale_price
FROM houses
"""

df = pd.read_sql(query, engine)

# Eğitimde kullandığımız aynı veri ayırma işlemi
X = df.drop(columns=["id", "sale_price"])
y = df["sale_price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Test verilerine ait ev ID'lerini al
test_ids = df.loc[X_test.index, "id"]

# Eğitilmiş modeli yükle
model = joblib.load("house_price_model.pkl")

# Tahmin yap
predictions = model.predict(X_test)

# Tahminleri tabloya kaydet
results = pd.DataFrame({
    "house_id": test_ids.values,
    "predicted_price": predictions,
    "actual_price": y_test.values
})

results.to_sql(
    "predictions",
    engine,
    if_exists="append",
    index=False
)

print("Tahminler PostgreSQL'e kaydedildi!")
print("Kaydedilen tahmin sayısı:", len(results))
