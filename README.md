# ✈ SkyDB — Havayolu Yönetim Sistemi
**Proje 1 · Python Flask + MongoDB · NoSQL**

---

## Proje Yapısı

```
havayolu/
├── app.py                  ← Flask uygulaması (tüm route'lar)
├── seed_data.py            ← Örnek veri yükleyici
├── requirements.txt        ← Python bağımlılıkları
├── README.md
└── templates/
    ├── base.html           ← Ana şablon (sidebar, navbar)
    ├── index.html          ← Dashboard
    ├── ucaklar.html        ← Uçak listesi
    ├── ucak_form.html      ← Uçak ekle / düzenle
    ├── ucuslar.html        ← Uçuş listesi
    ├── ucus_form.html      ← Uçuş ekle / düzenle
    ├── yolcular.html       ← Yolcu listesi
    ├── yolcu_form.html     ← Yolcu ekle / düzenle
    ├── yolcu_detay.html    ← Yolcu + uçuş geçmişi
    ├── rezervasyonlar.html ← Rezervasyon listesi
    ├── rezervasyon_form.html ← Rezervasyon ekle
    └── arama.html          ← Arama sonuçları
```

---

## MongoDB Koleksiyon Şeması

### ucaklar
```json
{
  "_id": ObjectId,
  "kod_numarasi": "TC-JFA",
  "marka": "Boeing",
  "model": "737-800",
  "yolcu_kapasitesi": 189,
  "menzil_km": 5765,
  "durum": "Aktif | Bakımda | Hizmetten Çıktı",
  "son_bakim": "2024-03-10",
  "olusturma_tarihi": "2024-08-01 10:00"
}
```

### ucuslar
```json
{
  "_id": ObjectId,
  "ucus_no": "TK-401",
  "kalkis_noktasi": "İstanbul (IST)",
  "varis_noktasi": "Ankara (ESB)",
  "ucus_tarihi": "2024-08-01",
  "ucus_saati": "07:30",
  "ucak_id": "ObjectId string → ucaklar",
  "durum": "Planlandı | Aktif | Tamamlandı | İptal",
  "olusturma_tarihi": "2024-08-01 10:00"
}
```

### yolcular
```json
{
  "_id": ObjectId,
  "yolcu_no": "Y-00001",
  "ad": "Ahmet",
  "soyad": "Yılmaz",
  "cep_tel": "0532 111 22 33",
  "is_tel": "0212 444 55 66",
  "ev_tel": "0216 777 88 99",
  "adres": "Kadıköy, İstanbul",
  "olusturma_tarihi": "2024-08-01 10:00"
}
```

### rezervasyonlar
```json
{
  "_id": ObjectId,
  "yolcu_id": "ObjectId string → yolcular",
  "ucus_id": "ObjectId string → ucuslar",
  "koltuk_no": "12A",
  "sinif": "Ekonomi | Business | First Class",
  "durum": "Onaylı | Bekliyor | İptal",
  "rezervasyon_tarihi": "2024-08-01 10:00"
}
```

---

## Kurulum

### 1. Gereksinimler
- Python 3.9+
- MongoDB 6.0+ (yerel kurulum)

### 2. MongoDB Kurulumu
Windows için: https://www.mongodb.com/try/download/community  
MongoDB'yi başlatın:
```bash
# Windows
net start MongoDB

# macOS/Linux
brew services start mongodb-community
# veya
mongod --dbpath /data/db
```

### 3. Projeyi Kurun
```bash
# Sanal ortam oluştur
python -m venv venv

# Aktifleştir
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

### 4. Örnek Veri Yükle (isteğe bağlı)
```bash
python seed_data.py
```

### 5. Uygulamayı Başlat
```bash
python app.py
```

Tarayıcıda açın: **http://127.0.0.1:5000**

---

## Özellikler

| Modül | İşlemler |
|-------|---------|
| 🛩️ Uçaklar | Listeleme, Ekleme, Düzenleme, Silme |
| 🛫 Uçuşlar | Listeleme, Ekleme, Düzenleme, Silme |
| 👥 Yolcular | Listeleme, Ekleme, Düzenleme, Silme, Detay + Uçuş Geçmişi |
| 🎫 Rezervasyonlar | Listeleme, Ekleme, İptal |
| 🔍 Arama | Yolcu adı, uçuş no, uçak kodu |
| 📊 Dashboard | İstatistikler, son uçuşlar |

---

## Neden NoSQL (MongoDB)?

PostgreSQL/MS SQL Server yerine MongoDB tercih edilmesinin nedenleri:
- **Esnek şema**: Yolcu bilgileri (opsiyonel telefon alanları) zorunlu alan kısıtı olmadan saklanabilir
- **JSON dokümanlar**: Python dict yapısıyla doğal entegrasyon
- **Ölçeklenebilirlik**: Büyük uçuş verisi için yatay ölçekleme
- **İlişkiler**: `ucak_id`, `yolcu_id`, `ucus_id` referanslarıyla ilişkisel mantık korunmuştur

---

*Veritabanı Tasarımı ve Analizi Proje Ödevi*
