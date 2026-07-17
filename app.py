from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "havayolu_gizli_anahtar_2024"

# MongoDB bağlantısı
client = MongoClient("mongodb://localhost:27017/")
db = client["havayolu_db"]

# Koleksiyonlar
ucaklar = db["ucaklar"]
ucuslar = db["ucuslar"]
yolcular = db["yolcular"]
rezervasyonlar = db["rezervasyonlar"]

# ─── ANASAYFA ────────────────────────────────────────────────────
@app.route("/")
def index():
    stats = {
        "ucak_sayisi":       ucaklar.count_documents({}),
        "ucus_sayisi":       ucuslar.count_documents({}),
        "yolcu_sayisi":      yolcular.count_documents({}),
        "rezervasyon_sayisi": rezervasyonlar.count_documents({}),
        "aktif_ucak":        ucaklar.count_documents({"durum": "Aktif"}),
        "bakim_ucak":        ucaklar.count_documents({"durum": "Bakımda"}),
    }
    son_ucuslar = list(ucuslar.find().sort("ucus_tarihi", -1).limit(5))
    return render_template("index.html", stats=stats, son_ucuslar=son_ucuslar)

# ─── UÇAKLAR ─────────────────────────────────────────────────────
@app.route("/ucaklar")
def ucaklar_liste():
    liste = list(ucaklar.find())
    return render_template("ucaklar.html", ucaklar=liste)

@app.route("/ucaklar/ekle", methods=["GET", "POST"])
def ucak_ekle():
    if request.method == "POST":
        yeni = {
            "kod_numarasi":    request.form["kod_numarasi"],
            "marka":           request.form["marka"],
            "model":           request.form["model"],
            "yolcu_kapasitesi": int(request.form["yolcu_kapasitesi"]),
            "menzil_km":       int(request.form["menzil_km"]),
            "durum":           request.form["durum"],
            "son_bakim":       request.form.get("son_bakim", ""),
            "olusturma_tarihi": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        ucaklar.insert_one(yeni)
        flash("Uçak başarıyla eklendi!", "success")
        return redirect(url_for("ucaklar_liste"))
    return render_template("ucak_form.html", ucak=None)

@app.route("/ucaklar/duzenle/<id>", methods=["GET", "POST"])
def ucak_duzenle(id):
    ucak = ucaklar.find_one({"_id": ObjectId(id)})
    if request.method == "POST":
        guncelleme = {
            "kod_numarasi":    request.form["kod_numarasi"],
            "marka":           request.form["marka"],
            "model":           request.form["model"],
            "yolcu_kapasitesi": int(request.form["yolcu_kapasitesi"]),
            "menzil_km":       int(request.form["menzil_km"]),
            "durum":           request.form["durum"],
            "son_bakim":       request.form.get("son_bakim", ""),
        }
        ucaklar.update_one({"_id": ObjectId(id)}, {"$set": guncelleme})
        flash("Uçak güncellendi!", "success")
        return redirect(url_for("ucaklar_liste"))
    return render_template("ucak_form.html", ucak=ucak)

@app.route("/ucaklar/sil/<id>")
def ucak_sil(id):
    ucaklar.delete_one({"_id": ObjectId(id)})
    flash("Uçak silindi.", "warning")
    return redirect(url_for("ucaklar_liste"))

# ─── UÇUŞLAR ─────────────────────────────────────────────────────
@app.route("/ucuslar")
def ucuslar_liste():
    liste = list(ucuslar.find())
    # Her uçuşa uçak bilgisi ekle
    for ucus in liste:
        if ucus.get("ucak_id"):
            try:
                ucak = ucaklar.find_one({"_id": ObjectId(ucus["ucak_id"])})
                ucus["ucak_bilgi"] = ucak
            except:
                ucus["ucak_bilgi"] = None
    return render_template("ucuslar.html", ucuslar=liste)

@app.route("/ucuslar/ekle", methods=["GET", "POST"])
def ucus_ekle():
    if request.method == "POST":
        yeni = {
            "ucus_no":        request.form["ucus_no"],
            "kalkis_noktasi": request.form["kalkis_noktasi"],
            "varis_noktasi":  request.form["varis_noktasi"],
            "ucus_tarihi":    request.form["ucus_tarihi"],
            "ucus_saati":     request.form["ucus_saati"],
            "ucak_id":        request.form["ucak_id"],
            "durum":          request.form["durum"],
            "olusturma_tarihi": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        ucuslar.insert_one(yeni)
        flash("Uçuş başarıyla eklendi!", "success")
        return redirect(url_for("ucuslar_liste"))
    aktif_ucaklar = list(ucaklar.find({"durum": "Aktif"}))
    return render_template("ucus_form.html", ucus=None, aktif_ucaklar=aktif_ucaklar)

@app.route("/ucuslar/duzenle/<id>", methods=["GET", "POST"])
def ucus_duzenle(id):
    ucus = ucuslar.find_one({"_id": ObjectId(id)})
    if request.method == "POST":
        guncelleme = {
            "ucus_no":        request.form["ucus_no"],
            "kalkis_noktasi": request.form["kalkis_noktasi"],
            "varis_noktasi":  request.form["varis_noktasi"],
            "ucus_tarihi":    request.form["ucus_tarihi"],
            "ucus_saati":     request.form["ucus_saati"],
            "ucak_id":        request.form["ucak_id"],
            "durum":          request.form["durum"],
        }
        ucuslar.update_one({"_id": ObjectId(id)}, {"$set": guncelleme})
        flash("Uçuş güncellendi!", "success")
        return redirect(url_for("ucuslar_liste"))
    aktif_ucaklar = list(ucaklar.find({"durum": "Aktif"}))
    return render_template("ucus_form.html", ucus=ucus, aktif_ucaklar=aktif_ucaklar)

@app.route("/ucuslar/sil/<id>")
def ucus_sil(id):
    ucuslar.delete_one({"_id": ObjectId(id)})
    flash("Uçuş silindi.", "warning")
    return redirect(url_for("ucuslar_liste"))

# ─── YOLCULAR ────────────────────────────────────────────────────
@app.route("/yolcular")
def yolcular_liste():
    liste = list(yolcular.find())
    return render_template("yolcular.html", yolcular=liste)

@app.route("/yolcular/ekle", methods=["GET", "POST"])
def yolcu_ekle():
    if request.method == "POST":
        yeni = {
            "yolcu_no": request.form["yolcu_no"],
            "ad":       request.form["ad"],
            "soyad":    request.form["soyad"],
            "is_tel":   request.form.get("is_tel", ""),
            "ev_tel":   request.form.get("ev_tel", ""),
            "cep_tel":  request.form["cep_tel"],
            "adres":    request.form.get("adres", ""),
            "olusturma_tarihi": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        yolcular.insert_one(yeni)
        flash("Yolcu başarıyla eklendi!", "success")
        return redirect(url_for("yolcular_liste"))
    return render_template("yolcu_form.html", yolcu=None)

@app.route("/yolcular/duzenle/<id>", methods=["GET", "POST"])
def yolcu_duzenle(id):
    yolcu = yolcular.find_one({"_id": ObjectId(id)})
    if request.method == "POST":
        guncelleme = {
            "yolcu_no": request.form["yolcu_no"],
            "ad":       request.form["ad"],
            "soyad":    request.form["soyad"],
            "is_tel":   request.form.get("is_tel", ""),
            "ev_tel":   request.form.get("ev_tel", ""),
            "cep_tel":  request.form["cep_tel"],
            "adres":    request.form.get("adres", ""),
        }
        yolcular.update_one({"_id": ObjectId(id)}, {"$set": guncelleme})
        flash("Yolcu güncellendi!", "success")
        return redirect(url_for("yolcular_liste"))
    return render_template("yolcu_form.html", yolcu=yolcu)

@app.route("/yolcular/sil/<id>")
def yolcu_sil(id):
    yolcular.delete_one({"_id": ObjectId(id)})
    flash("Yolcu silindi.", "warning")
    return redirect(url_for("yolcular_liste"))

@app.route("/yolcular/detay/<id>")
def yolcu_detay(id):
    yolcu = yolcular.find_one({"_id": ObjectId(id)})
    # Yolcunun rezervasyonlarını bul
    rezerv_listesi = list(rezervasyonlar.find({"yolcu_id": id}))
    for r in rezerv_listesi:
        if r.get("ucus_id"):
            try:
                ucus = ucuslar.find_one({"_id": ObjectId(r["ucus_id"])})
                r["ucus_bilgi"] = ucus
            except:
                r["ucus_bilgi"] = None
    return render_template("yolcu_detay.html", yolcu=yolcu, rezervasyonlar=rezerv_listesi)

# ─── REZERVASYONLAR ──────────────────────────────────────────────
@app.route("/rezervasyonlar")
def rezervasyonlar_liste():
    liste = list(rezervasyonlar.find())
    for r in liste:
        try:
            r["yolcu_bilgi"] = yolcular.find_one({"_id": ObjectId(r["yolcu_id"])})
            r["ucus_bilgi"]  = ucuslar.find_one({"_id": ObjectId(r["ucus_id"])})
        except:
            r["yolcu_bilgi"] = None
            r["ucus_bilgi"]  = None
    return render_template("rezervasyonlar.html", rezervasyonlar=liste)

@app.route("/rezervasyonlar/ekle", methods=["GET", "POST"])
def rezervasyon_ekle():
    if request.method == "POST":
        yeni = {
            "yolcu_id":         request.form["yolcu_id"],
            "ucus_id":          request.form["ucus_id"],
            "koltuk_no":        request.form["koltuk_no"],
            "sinif":            request.form["sinif"],
            "durum":            request.form["durum"],
            "rezervasyon_tarihi": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        rezervasyonlar.insert_one(yeni)
        flash("Rezervasyon başarıyla oluşturuldu!", "success")
        return redirect(url_for("rezervasyonlar_liste"))
    tum_yolcular = list(yolcular.find())
    tum_ucuslar  = list(ucuslar.find({"durum": {"$in": ["Planlandı", "Aktif"]}}))
    return render_template("rezervasyon_form.html",
                           rezervasyon=None,
                           yolcular=tum_yolcular,
                           ucuslar=tum_ucuslar)

@app.route("/rezervasyonlar/sil/<id>")
def rezervasyon_sil(id):
    rezervasyonlar.delete_one({"_id": ObjectId(id)})
    flash("Rezervasyon iptal edildi.", "warning")
    return redirect(url_for("rezervasyonlar_liste"))

# ─── ARAMA ───────────────────────────────────────────────────────
@app.route("/arama")
def arama():
    q = request.args.get("q", "").strip()
    sonuclar = {"yolcular": [], "ucuslar": [], "ucaklar": []}
    if q:
        sonuclar["yolcular"] = list(yolcular.find({
            "$or": [
                {"ad":      {"$regex": q, "$options": "i"}},
                {"soyad":   {"$regex": q, "$options": "i"}},
                {"yolcu_no":{"$regex": q, "$options": "i"}},
            ]
        }))
        sonuclar["ucuslar"] = list(ucuslar.find({
            "$or": [
                {"ucus_no":        {"$regex": q, "$options": "i"}},
                {"kalkis_noktasi": {"$regex": q, "$options": "i"}},
                {"varis_noktasi":  {"$regex": q, "$options": "i"}},
            ]
        }))
        sonuclar["ucaklar"] = list(ucaklar.find({
            "$or": [
                {"kod_numarasi": {"$regex": q, "$options": "i"}},
                {"marka":        {"$regex": q, "$options": "i"}},
                {"model":        {"$regex": q, "$options": "i"}},
            ]
        }))
    return render_template("arama.html", sonuclar=sonuclar, q=q)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
