# Akıllı Ev Fiyat Tahmin Sistemi

## Proje Hakkında

Bu proje, evlerin bazı özelliklerini kullanarak tahmini satış fiyatını hesaplayan bir makine öğrenmesi uygulamasıdır.

Sistem Python ve PostgreSQL kullanılarak geliştirilmiştir.

## Kullanılan Teknolojiler

- Python
- PostgreSQL
- Pandas
- Scikit-learn
- Streamlit
- SQLAlchemy

## Projenin Özellikleri

- Ev verilerini PostgreSQL veritabanında saklama
- SQL sorguları ile verileri alma
- Random Forest algoritması ile fiyat tahmini
- Tahmin sonuçlarını veritabanına kaydetme
- Son tahminleri arayüzde listeleme

## Model Performansı

- MAE: 20,299.87
- RMSE: 29,996.46
- R²: 0.8827

## Çalıştırma

Gerekli paketleri yükleyin:

```bash
pip install -r requirements.txt
```

Uygulamayı başlatın:

```bash
streamlit run app.py
```

Not: Uygulamanın çalışması için PostgreSQL veritabanı ve `.env` bağlantı ayarlarının hazırlanması gerekir.

## Veri Seti

Kaggle House Prices: Advanced Regression Techniques veri seti kullanılmıştır.

Veriler Ames, Iowa, ABD konut piyasasına aittir.