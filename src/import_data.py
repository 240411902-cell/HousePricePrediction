import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine

# Veritabanı bağlantısı
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# CSV dosyasını oku
df = pd.read_csv("data/train.csv")

# Kullanacağımız sütunları seç ve isimlerini düzenle
df = df[[
    "OverallQual",
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "GarageCars",
    "YearBuilt",
    "Neighborhood",
    "SalePrice"
]]

df.columns = [
    "overall_qual",
    "living_area",
    "bedrooms",
    "full_bath",
    "garage_cars",
    "year_built",
    "neighborhood",
    "sale_price"
]

# Verileri PostgreSQL'e aktar
df.to_sql(
    "houses",
    engine,
    if_exists="append",
    index=False
)

print("Veriler başarıyla PostgreSQL'e aktarıldı!")
print("Aktarılan ev sayısı:", len(df))
