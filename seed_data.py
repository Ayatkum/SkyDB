"""
Örnek veri yükleyici — python seed_data.py komutuyla çalıştırın.
"""
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["havayolu_db"]

# Koleksiyonları temizle
db.ucaklar.drop()
db.ucuslar.drop()
db.yolcular.drop()
db.rezervasyonlar.drop()

# ── Uçaklar ──────────────────────────────────────────────────────
ucak_verileri = [
    {"kod_numarasi": "TC-JFA", "marka": "Boeing",  "model": "737-800",  "yolcu_kapasitesi": 189, "menzil_km": 5765, "durum": "Aktif",   "son_bakim": "2024-03-10"},
    {"kod_numarasi": "TC-JHU", "marka": "Airbus",  "model": "A320neo",  "yolcu_kapasitesi": 180, "menzil_km": 6300, "durum": "Aktif",   "son_bakim": "2024-04-22"},
    {"kod_numarasi": "TC-LKA", "marka": "Airbus",  "model": "A321XLR",  "yolcu_kapasitesi": 220, "menzil_km": 8700, "durum": "Bakımda", "son_bakim": "2024-05-01"},
    {"kod_numarasi": "TC-MNA", "marka": "Boeing",  "model": "777-300ER","yolcu_kapasitesi": 396, "menzil_km": 13650,"durum": "Aktif",   "son_bakim": "2024-02-15"},
    {"kod_numarasi": "TC-SUA", "marka": "Airbus",  "model": "A350-900", "yolcu_kapasitesi": 369, "menzil_km": 15000,"durum": "Aktif",   "son_bakim": "2024-01-30"},
]
for u in ucak_verileri:
    u["olusturma_tarihi"] = datetime.now().strftime("%Y-%m-%d %H:%M")

ucak_ids = db.ucaklar.insert_many(ucak_verileri).inserted_ids
print(f"✅ {len(ucak_ids)} uçak eklendi.")

# ── Uçuşlar ──────────────────────────────────────────────────────
ucus_verileri = [
    {"ucus_no": "TK-401", "kalkis_noktasi": "İstanbul (IST)", "varis_noktasi": "Ankara (ESB)",   "ucus_tarihi": "2024-08-01", "ucus_saati": "07:30", "ucak_id": str(ucak_ids[0]), "durum": "Tamamlandı"},
    {"ucus_no": "TK-402", "kalkis_noktasi": "Ankara (ESB)",   "varis_noktasi": "İstanbul (IST)", "ucus_tarihi": "2024-08-01", "ucus_saati": "10:00", "ucak_id": str(ucak_ids[0]), "durum": "Tamamlandı"},
    {"ucus_no": "TK-501", "kalkis_noktasi": "İstanbul (SAW)", "varis_noktasi": "Londra (LHR)",   "ucus_tarihi": "2024-08-05", "ucus_saati": "14:15", "ucak_id": str(ucak_ids[3]), "durum": "Tamamlandı"},
    {"ucus_no": "TK-210", "kalkis_noktasi": "İzmir (ADB)",    "varis_noktasi": "İstanbul (IST)", "ucus_tarihi": "2024-08-10", "ucus_saati": "09:45", "ucak_id": str(ucak_ids[1]), "durum": "Tamamlandı"},
    {"ucus_no": "TK-720", "kalkis_noktasi": "İstanbul (IST)", "varis_noktasi": "Dubai (DXB)",    "ucus_tarihi": "2024-09-01", "ucus_saati": "23:55", "ucak_id": str(ucak_ids[4]), "durum": "Planlandı"},
    {"ucus_no": "TK-123", "kalkis_noktasi": "İstanbul (IST)", "varis_noktasi": "New York (JFK)", "ucus_tarihi": "2024-09-15", "ucus_saati": "11:30", "ucak_id": str(ucak_ids[3]), "durum": "Planlandı"},
]
for u in ucus_verileri:
    u["olusturma_tarihi"] = datetime.now().strftime("%Y-%m-%d %H:%M")

ucus_ids = db.ucuslar.insert_many(ucus_verileri).inserted_ids
print(f"✅ {len(ucus_ids)} uçuş eklendi.")

# ── Yolcular ─────────────────────────────────────────────────────
yolcu_verileri = [
    {"yolcu_no": "Y-00001", "ad": "Ahmet",   "soyad": "Yılmaz",  "cep_tel": "0532 111 22 33", "is_tel": "0212 444 55 66", "ev_tel": "0216 777 88 99", "adres": "Kadıköy, İstanbul"},
    {"yolcu_no": "Y-00002", "ad": "Ayşe",    "soyad": "Kaya",    "cep_tel": "0544 222 33 44", "is_tel": "0312 111 22 33", "ev_tel": "",               "adres": "Çankaya, Ankara"},
    {"yolcu_no": "Y-00003", "ad": "Mehmet",  "soyad": "Demir",   "cep_tel": "0555 333 44 55", "is_tel": "",               "ev_tel": "0232 999 00 11", "adres": "Bornova, İzmir"},
    {"yolcu_no": "Y-00004", "ad": "Fatma",   "soyad": "Çelik",   "cep_tel": "0506 444 55 66", "is_tel": "0212 666 77 88", "ev_tel": "",               "adres": "Beşiktaş, İstanbul"},
    {"yolcu_no": "Y-00005", "ad": "Ali",     "soyad": "Şahin",   "cep_tel": "0533 555 66 77", "is_tel": "",               "ev_tel": "",               "adres": "Nilüfer, Bursa"},
]
for y in yolcu_verileri:
    y["olusturma_tarihi"] = datetime.now().strftime("%Y-%m-%d %H:%M")

yolcu_ids = db.yolcular.insert_many(yolcu_verileri).inserted_ids
print(f"✅ {len(yolcu_ids)} yolcu eklendi.")

# ── Rezervasyonlar ───────────────────────────────────────────────
rezervasyon_verileri = [
    {"yolcu_id": str(yolcu_ids[0]), "ucus_id": str(ucus_ids[0]), "koltuk_no": "12A", "sinif": "Ekonomi",   "durum": "Onaylı"},
    {"yolcu_id": str(yolcu_ids[1]), "ucus_id": str(ucus_ids[0]), "koltuk_no": "14B", "sinif": "Ekonomi",   "durum": "Onaylı"},
    {"yolcu_id": str(yolcu_ids[2]), "ucus_id": str(ucus_ids[2]), "koltuk_no": "3A",  "sinif": "Business",  "durum": "Onaylı"},
    {"yolcu_id": str(yolcu_ids[0]), "ucus_id": str(ucus_ids[4]), "koltuk_no": "22C", "sinif": "Ekonomi",   "durum": "Bekliyor"},
    {"yolcu_id": str(yolcu_ids[3]), "ucus_id": str(ucus_ids[5]), "koltuk_no": "1A",  "sinif": "First Class","durum": "Onaylı"},
    {"yolcu_id": str(yolcu_ids[4]), "ucus_id": str(ucus_ids[3]), "koltuk_no": "18D", "sinif": "Ekonomi",   "durum": "Onaylı"},
]
for r in rezervasyon_verileri:
    r["rezervasyon_tarihi"] = datetime.now().strftime("%Y-%m-%d %H:%M")

rez_ids = db.rezervasyonlar.insert_many(rezervasyon_verileri).inserted_ids
print(f"✅ {len(rez_ids)} rezervasyon eklendi.")

print("\n🎉 Tüm örnek veriler başarıyla yüklendi!")
print("▶  Şimdi: python app.py")
print("▶  Tarayıcı: http://127.0.0.1:5000")
