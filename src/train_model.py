
import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import numpy as np

# PostgreSQL bağlantısı
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
# Verileri doğrudan veritabanından al
query = """
SELECT overall_qual, living_area, bedrooms,
       full_bath, garage_cars, year_built, sale_price
FROM houses
"""

df = pd.read_sql(query, engine)

print("Veriler PostgreSQL'den alındı.")
print("Toplam kayıt:", len(df))

# Girdi ve hedef değişkenleri ayır
X = df.drop("sale_price", axis=1)
y = df["sale_price"]

# Eğitim ve test verilerini ayır
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Random Forest modelini oluştur ve eğit
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Test verileri üzerinde tahmin yap
predictions = model.predict(X_test)

# Performans ölçümleri
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\nModel performansı:")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2:", round(r2, 4))

# Eğitilmiş modeli kaydet
joblib.dump(model, "house_price_model.pkl")

print("\nModel başarıyla kaydedildi!")
