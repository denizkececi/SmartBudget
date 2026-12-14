# SmartBudget

SmartBudget, Python öğrenirken geliştirdiğim basit bir gelir ve gider takip uygulamasıdır.

Projede kendi gelir ve gider kayıtlarımı ekleyebiliyor, toplam bakiyeyi görebiliyor ve harcamalarımı aylık olarak takip edebiliyorum.

## Özellikler

- Gelir ve gider ekleme
- İşlem kategorisi seçme
- Toplam gelir, gider ve kalan bakiyeyi görüntüleme
- İşlem geçmişini tablo olarak görme
- Kayıt silme
- Aylık harcamaları grafik üzerinde inceleme

## Kullanılan teknolojiler

- Python
- Streamlit
- SQLite
- Pandas

## Gereksinimler

- Python 3.9 veya üstü

## Kurulum ve çalıştırma

Projeyi indirdikten sonra proje klasöründe bir terminal aç.

**1. Sanal ortam oluştur**

```
python -m venv venv
```

**2. Sanal ortamı aktif et**

Windows:

```
venv\Scripts\activate
```

Mac / Linux:

```
source venv/bin/activate
```

**3. Gerekli kütüphaneleri yükle**

```
pip install -r requirements.txt
```

**4. Uygulamayı başlat**

```
python -m streamlit run app.py
```

Uygulama tarayıcıda otomatik açılır. Açılmazsa terminalde yazan adrese git (genellikle `http://localhost:8501`).

Sonraki açılışlarda yalnızca 2. ve 4. adımlar yeterlidir.

> Windows'ta `python` komutu tanınmazsa `py` komutunu dene.

## Veriler

Kayıtlar proje klasöründe `smartbudget.db` adlı yerel bir SQLite dosyasında tutulur. Dosya ilk çalıştırmada otomatik oluşur ve GitHub'a yüklenmez.

## Proje yapısı

```
SmartBudget/
├── app.py            # Streamlit arayüzü
├── database.py       # SQLite işlemleri
├── requirements.txt  # Gerekli kütüphaneler
└── README.md
```

## Geliştirici

Deniz Keçeci
SmartBudget Python öğrenme sürecimin bir parçası olarak yaptığım bir proje. Temel Python, SQLite ve Streamlit kullanımını pratik etmek için geliştirdim. Kodda geliştirilebilecek yerler olabilir. Öneri ve geri bildirimlere açığım. 