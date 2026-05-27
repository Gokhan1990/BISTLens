# BISTLens 📈

**BISTLens**, Borsa İstanbul'da işlem gören BIST 30 ve BIST 100 hisseleri için tasarlanmış, anlık piyasa analizi, teknik indikatörler, haber akışı ve şirket temel verilerini tek ekranda toplayan gerçek zamanlı bir finansal analiz panosudur. 

"Dark Modernist" tasarım sistemiyle inşa edilmiş olan platform, profesyonel finansal terminal deneyimini modern web teknolojileri ile birleştirir.

---

## 🌟 Temel Özellikler

* **BIST30 & BIST100 Desteği**: İki farklı endeks arasında anlık geçiş imkanı.
* **Algoritmik Trend Tespiti**: Hisse senedi fiyatı, MA20, MA50 ve RSI indikatörleri kullanılarak otomatik `Bullish` (Yükseliş), `Bearish` (Düşüş) veya `Neutral` (Nötr) sinyali üretimi.
* **Gelişmiş Grafikler (Recharts)**: Her hisse için Fiyat, Hacim ve RSI (14) grafiklerinin 1 Aylık, 6 Aylık ve 1 Yıllık periyotlarda görselleştirilmesi.
* **Temel Analiz (Fundamentals)**: F/K (P/E), İleri F/K, PD/DD (Price/Book), Piyasa Değeri, Temettü Verimi (Dividend Yield) verilerinin gösterimi.
* **Ortaklık Yapısı (Ownership)**: Kurumsal yatırımcı oranı, içeriden sahiplik, dolaşımdaki pay ve toplam ödenmiş sermaye adetleri.
* **Anlık Haber Akışı**: Şirketlerle ilgili uluslararası kaynaklardan çekilen en güncel 5 haber ve analiz.
* **İki Dil Desteği (i18n)**: Tek tıkla Türkçe (TR) ve İngilizce (EN) arayüz geçişi.
* **Obsidian Entegrasyonu**: Analiz edilen hisselerin teknik verilerini otomatik olarak lokal Obsidian kasanıza (Vault) `.md` formatında günlük raporlar olarak kaydeder.

---

## 🏗️ Mimari & Teknoloji Yığını (Tech Stack)

Uygulama mikroservis mimarisine uygun olarak Backend ve Frontend olmak üzere iki ana bileşenden oluşmaktadır.

### Backend (Python)
* **Framework:** [FastAPI](https://fastapi.tiangolo.com/) - Yüksek performanslı ve asenkron API sunucusu.
* **Veri Kaynağı:** `yfinance` & `pandas` - Yahoo Finance üzerinden BIST hisselerini `.IS` uzantısıyla (Örn: `THYAO.IS`) çeker.
* **Hesaplamalar:** `numpy` - MACD, RSI, Volatilite ve Momentum (1A) hesaplamaları bu katmanda anlık olarak yapılır.
* **Lokal Depolama:** Özelleştirilmiş bir `storage.py` ile sonuçları `.md` dosyalarına derleyerek Obsidian ile bağlantı kurar.

### Frontend (React)
* **Framework:** React 19 + Vite 8
* **Stil & Tasarım:** Tailwind CSS v4
* **Tasarım Sistemi:** Özelleştirilmiş renk paleti (`bg-bg-primary: #0A0B0D`, `signal-bullish: #10B981`)
* **Veri Görselleştirme:** [Recharts](https://recharts.org/) (LineChart, BarChart)
* **İkonlar:** `lucide-react`
* **Routing:** `react-router-dom`

### Altyapı & Dağıtım
* **Containerization:** Docker & Docker Compose
* **Sunucu:** Nginx (Frontend Single Page Application (SPA) routing yönetimi için)

---

## 🚀 Kurulum & Çalıştırma

Projeyi lokal makinenizde çalıştırmak için bilgisayarınızda **Docker** ve **Docker Compose** kurulu olmalıdır.

1. Proje dizinine gidin:
```bash
cd finansalAsistan
```

2. Docker ile projeyi derleyip ayağa kaldırın:
```bash
docker-compose up -d --build
```

3. Kurulum tamamlandıktan sonra tarayıcınızdan şu adrese gidin:
**[http://localhost:3001](http://localhost:3001)**

### Port Konfigürasyonu
Uygulama port çakışmalarını önlemek için varsayılan portlar yerine alternatif portlar kullanır:
* **Frontend (React/Nginx):** `3001`
* **Backend (FastAPI):** `8001`

---

## 📂 Proje Dizin Yapısı

```text
finansalAsistan/
├── backend/
│   ├── analytics.py        # İndikatör matematiksel hesaplamaları
│   ├── main.py             # FastAPI router ve endpointleri
│   ├── storage.py          # Obsidian Vault dosya kayıt sistemi
│   ├── requirements.txt    # Python bağımlılıkları
│   └── Dockerfile          # Python 3.12-slim imajı
├── frontend/
│   ├── src/
│   │   ├── context/        # Dil seçenekleri (TR/EN) state yönetimi
│   │   ├── locales/        # Çeviri dosyaları
│   │   ├── pages/          # Dashboard ve StockDetail ekranları
│   │   ├── App.tsx         # Uygulama iskeleti ve Router
│   │   └── index.css       # Tailwind 4 ayarları ve CSS değişkenleri
│   ├── nginx.conf          # Nginx SPA yönlendirme ayarları
│   └── package.json        # Node bağımlılıkları
├── DESIGN.md               # UI/UX renk ve tipografi standartları
├── docker-compose.yml      # Servislerin orkestrasyonu
└── README.md               # Proje dökümantasyonu
```

---

## 📡 API Endpointleri

Uygulamanın arkaplanı `http://localhost:8001` üzerinden aşağıdaki public endpointleri sunar:

* `GET /stocks?index=bist30` : BIST30 veya BIST100 hisse listesini döndürür.
* `GET /stocks/{symbol}` : İstenen hissenin detaylı analizini (Haberler, temeller, indikatörler, geçmiş veriler) döndürür.
* `GET /analysis/daily?index=bist30` : İlgili endeksteki tüm hisselerin genel durum özetini çeker.
* `POST /refresh?index=bist30` : Backend'deki in-memory cache'i (önbelleği) temizleyerek güncel fiyat ve oranları tekrar hesaplar.

---

> *BISTLens bir yatırım tavsiyesi aracı değildir. Buradaki veriler algoritmik teknik göstergelerden ibarettir.*
