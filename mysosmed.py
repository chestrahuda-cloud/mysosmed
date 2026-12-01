# app.py - My Sosmed
# Cara jalanin: python app.py -> buka http://localhost:5000

from flask import Flask
app = Flask(__name__)

# ===== INI YANG KAMU UBAH - NAMA & LINK AKUN =====
# Ganti username-nya aja, link otomatis keubah
AKUN = [
    # --- 2 AKUN TIKTOK ---
    {"nama": "TikTok 1 - Chestra", "user": "ch3stra", "jenis": "tiktok", "emoji": "🎵"},
    {"nama": "TikTok 2 - Chestra", "user": "chstra_", "jenis": "tiktok", "emoji": "🎵"},

    # --- 3 AKUN IG ---
    {"nama": "IG Utama - Chestra", "user": "chestraa_", "jenis": "ig", "emoji": "📸"},
    {"nama": "IG Kedua", "user": "_ch3ssss", "jenis": "ig", "emoji": "📸"},
    {"nama": "IG Ketiga", "user": "m0nallll", "jenis": "ig", "emoji": "📸"},
]

@app.route("/")
def home():
    cards = ""
    for a in AKUN:
        if a["jenis"] == "tiktok":
            link = f"https://www.tiktok.com/@{a['user']}"
            warna = "linear-gradient(135deg,#000000,#25F4EE,#FE2C55)"
            tombol = "Buka di TikTok"
        else:
            link = f"https://www.instagram.com/{a['user']}/"
            warna = "linear-gradient(135deg,#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5)"
            tombol = "Buka di Instagram"

        cards += f"""
        <a class="card" href="{link}" target="_blank" style="background:{warna}">
            <div class="emoji">{a['emoji']}</div>
            <h2>{a['nama']}</h2>
            <p>@{a['user']}</p>
            <span class="btn">{tombol} ↗</span>
        </a>
        """

    return f"""
    <!DOCTYPE html>
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>My Sosmed</title>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; font-family:Arial,sans-serif; }}
      body {{
        min-height:100vh; color:white; text-align:center; padding:30px 16px;
        background: linear-gradient(-45deg, #0f0c29, #302b63, #24243e, #ff2d55, #00c6ff);
        background-size: 400% 400%; animation: bg 12s ease infinite;
        overflow-x:hidden;
      }}
      @keyframes bg {{ 0%{{background-position:0% 50%}} 50%{{background-position:100% 50%}} 100%{{background-position:0% 50%}} }}
      h1 {{ font-size:42px; text-shadow:0 0 20px #fff; animation: float 3s ease-in-out infinite; }}
      @keyframes float {{ 0%,100%{{transform:translateY(0)}} 50%{{transform:translateY(-10px)}} }}
      .sub {{ opacity:0.8; margin:8px 0 28px; }}
      .card {{
        display:block; text-decoration:none; color:white; margin:16px auto; max-width:420px;
        padding:22px; border-radius:22px; box-shadow:0 10px 30px rgba(0,0,0,0.4);
        animation: masuk 0.8s ease both; transition:0.2s; border:2px solid rgba(255,255,255,0.5);
      }}
      .card:nth-child(2){{animation-delay:0.1s}} .card:nth-child(3){{animation-delay:0.2s}}
      .card:nth-child(4){{animation-delay:0.3s}} .card:nth-child(5){{animation-delay:0.4s}}
      @keyframes masuk {{ from{{opacity:0; transform:translateY(30px) scale(0.9)}} to{{opacity:1; transform:none}} }}
      .card:active {{ transform:scale(0.95); }}
      .emoji {{ font-size:48px; }}
      .btn {{ display:inline-block; margin-top:12px; background:white; color:black; padding:10px 18px; border-radius:99px; font-weight:bold; }}
    </style></head>
    <body>
      <h1>✨ My Sosmed ✨</h1>
      <p class="sub">Klik salah satu, langsung kebuka aplikasinya</p>
      {cards}
      <p style="margin-top:20px; opacity:0.6; font-size:12px;">Made by Chestra</p>
    </body></html>
    """

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)