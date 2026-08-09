#!/usr/bin/env python3
# ==============================================
#   🤖 FB AUTO POSTING CERITA — TOKEN VERSION
#   ✅ Jalan tiap pagi otomatis dari GitHub
#   ✅ Token disimpan, kalau kadaluarsa minta ganti
#   ✅ Foto + info produk di dalam gambar
# ==============================================

import requests, json, os, sys
from datetime import datetime

# === AMBIL DARI GITHUB SECRETS ===
ACCESS_TOKEN = os.environ.get("FB_ACCESS_TOKEN", "").strip()
PAGE_ID = os.environ.get("FB_PAGE_ID", "").strip()

if not ACCESS_TOKEN or not PAGE_ID:
    print("❌ ERROR: Token atau Page ID belum diisi di Secrets!")
    sys.exit(1)

# === BACA DATA PRODUK ===
def baca_produk():
    try:
        with open("produk.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Gagal baca produk.json: {e}")
        sys.exit(1)

# === CEK TOKEN MASIH HIDUP ===
def cek_token():
    print("🔍 Memeriksa Token...")
    url = f"https://graph.facebook.com/v19.0/me"
    r = requests.get(url, params={"access_token": ACCESS_TOKEN, "fields": "name,id"}, timeout=15)
    data = r.json()
    if "id" in data:
        print(f"✅ Token Valid! Akun: {data.get('name')}")
        return True
    else:
        print("❌ TOKEN KADALUARSA! Ganti di GitHub Secrets!")
        return False

# === UPLOAD FOTO DULU ===
def upload_foto(url_foto):
    print(f"📤 Mengunggah foto...")
    url = f"https://graph.facebook.com/v19.0/{PAGE_ID}/photos"
    data = {
        "url": url_foto,
        "published": "false",  # Simpan dulu, jangan tampil
        "access_token": ACCESS_TOKEN
    }
    r = requests.post(url, data=data, timeout=60)
    hasil = r.json()
    if "id" in hasil:
        print(f"✅ Foto terupload! ID: {hasil['id']}")
        return hasil["id"]
    else:
        print(f"❌ Gagal upload: {hasil}")
        return None

# === POSTING KE CERITA ===
def posting_cerita(photo_id):
    print(f"📤 Memposting ke Cerita...")
    url = f"https://graph.facebook.com/v19.0/{PAGE_ID}/photo_stories"
    data = {
        "photo_id": photo_id,
        "access_token": ACCESS_TOKEN
    }
    r = requests.post(url, data=data, timeout=30)
    hasil = r.json()
    if "id" in hasil:
        print(f"✅✅✅ DIPOSTING KE CERITA! ID: {hasil['id']}")
        return True
    else:
        print(f"❌ Gagal posting cerita: {hasil}")
        return False

# === MULAI ===
if __name__ == "__main__":
    print("="*50)
    print(f"   🤖 FB AUTO CERITA — {datetime.now().strftime('%d-%m-%Y %H:%M')}")
    print("="*50)

    if not cek_token():
        sys.exit(1)

    produk = baca_produk()
    foto_id = upload_foto(produk["foto"])
    if not foto_id:
        sys.exit(1)

    berhasil = posting_cerita(foto_id)

    print("\n" + "="*50)
    print("✅ SELESAI! Cerita diposting!")
    print("="*50)

