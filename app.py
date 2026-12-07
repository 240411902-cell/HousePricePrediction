import os
from dotenv import load_dotenv
import streamlit as st
import joblib
import pandas as pd
from sqlalchemy import create_engine

# Sayfa ayarları
st.set_page_config(
    page_title="Akıllı Ev Fiyat Tahmini",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Akıllı Ev Fiyat Tahmin Sistemi")
st.write("Evin özelliklerini girerek tahmini satış fiyatını öğrenin.")

# Modeli yükle
model = joblib.load("house_price_model.pkl")

# Veritabanı bağlantısı
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    st.error("Veritabanı bağlantı adresi bulunamadı.")
    st.stop()

engine = create_engine(DATABASE_URL)

st.subheader("Ev Bilgileri")

overall_qual = st.slider("Genel ev kalitesi", 1, 10, 7)
living_area = st.number_input("Yaşam alanı (sq ft)", 300, 6000, 1700)
bedrooms = st.number_input("Yatak odası sayısı", 0, 10, 3)
full_bath = st.number_input("Banyo sayısı", 0, 5, 2)
garage_cars = st.number_input("Garaj kapasitesi", 0, 5, 2)
year_built = st.number_input("Yapım yılı", 1870, 2026, 2000)

if st.button("Ev Fiyatını Tahmin Et"):
    house = pd.DataFrame([{
        "overall_qual": overall_qual,
        "living_area": living_area,
        "bedrooms": bedrooms,
        "full_bath": full_bath,
        "garage_cars": garage_cars,
        "year_built": year_built
    }])

    predicted_price = model.predict(house)[0]

    # Tahmini veritabanına kaydet
    with engine.begin() as connection:
        connection.exec_driver_sql(
            """
            INSERT INTO predictions
            (house_id, predicted_price, actual_price)
            VALUES (NULL, %s, NULL)
            """,
            (float(predicted_price),)
        )

    st.success("Tahmin başarıyla oluşturuldu!")
    st.metric("Tahmini Ev Fiyatı", f"${predicted_price:,.2f}")
    st.info("Tahmin sonucu PostgreSQL veritabanına kaydedildi.")
st.divider()

st.subheader("📊 Son Tahminler")

history_query = """
SELECT
    id,
    predicted_price,
    actual_price,
    prediction_date AT TIME ZONE 'UTC'
                     AT TIME ZONE 'Europe/Istanbul' AS prediction_date
FROM predictions
ORDER BY id DESC
LIMIT 10
"""
history = pd.read_sql(history_query, engine)

if not history.empty:
    history.columns = [
        "Kayıt No",
        "Tahmini Fiyat ($)",
        "Gerçek Fiyat ($)",
        "Tahmin Tarihi"
    ]

    st.dataframe(history, use_container_width=True)
else:
    st.info("Henüz tahmin kaydı bulunmuyor.")