# 🧵 Twitter Thread Generator Bot

Bot Telegram yang menganalisis website project secara mendalam dan membuat Twitter thread yang informatif, engaging, dan bebas halusinasi untuk kebutuhan kontes.

## ✨ Fitur Utama

- 🔍 **Deep Web Scraping** – Scrape halaman utama + sub-pages penting (docs, about, features)
- 🤖 **Groq AI (LLaMA 3.3 70B)** – Model terbaik untuk konten berkualitas tinggi
- 🚫 **Anti-Hallusinasi** – Hanya menggunakan data nyata dari website, tidak mengarang
- 📱 **Thread Terstruktur** – 10-15 tweet yang saling berkaitan & siap posting
- 🇮🇩 **Bahasa Indonesia** – Konten natural dalam bahasa Indonesia yang engaging

## 📋 Struktur Thread yang Dibuat

| # | Bagian | Isi |
|---|--------|-----|
| 1 | **Hook** | Kalimat pembuka powerful yang bikin penasaran |
| 2 | **Problem** | Masalah yang dipecahkan project |
| 3 | **Solution** | Solusi yang ditawarkan |
| 4 | **How It Works** | Cara kerja teknologi (mudah dipahami) |
| 5 | **Key Features** | Fitur unggulan & pembeda |
| 6 | **Use Case Nyata** | Contoh penggunaan konkret |
| 7 | **Ecosystem/Tech** | Teknologi & integrasi |
| 8 | **Traction/Data** | Metrics & pencapaian (jika tersedia) |
| 9 | **Why It Matters** | Pentingnya untuk masa depan |
| 10 | **CTA** | Call to action |
| 11-15 | **Bonus Insights** | Insight tambahan (jika data cukup) |

## 🚀 Cara Setup

### 1. Clone & Install Dependencies

```bash
git clone <repo>
cd twitter_thread_bot
pip install -r requirements.txt
```

### 2. Dapatkan API Keys

**Telegram Bot Token:**
1. Buka Telegram, cari `@BotFather`
2. Kirim `/newbot`
3. Ikuti instruksi & copy token

**Groq API Key:**
1. Daftar di [console.groq.com](https://console.groq.com)
2. Buat API Key baru (gratis!)
3. Copy API key

### 3. Konfigurasi .env

```bash
cp .env.example .env
```

Edit file `.env`:
```
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrSTUvwxYZ
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxx
```

### 4. Jalankan Bot

```bash
python bot.py
```

## 📱 Cara Penggunaan Bot

1. Buka bot di Telegram
2. Kirim `/start`
3. Kirim URL project (contoh: `https://uniswap.org`)
4. Tunggu 30-60 detik
5. Thread siap diposting! 🎉

## 🏗️ Arsitektur

```
bot.py                  # Main bot Telegram
thread_generator.py     # Core logic
  ├── WebScraper        # Deep web scraping dengan aiohttp + BeautifulSoup
  └── ThreadGenerator   # Orchestrator + Groq AI integration
```

### Alur Kerja

```
User kirim URL
      ↓
WebScraper.deep_scrape()
  ├── Fetch halaman utama
  ├── Extract: title, meta, headings, paragraphs, lists
  └── Fetch sub-pages penting (about, docs, features)
      ↓
compile_research()
  └── Gabungkan semua data menjadi satu teks terstruktur
      ↓
Groq API (LLaMA 3.3 70B)
  └── Generate 10-15 tweets berdasarkan HANYA data riset
      ↓
Validasi & Format
  └── Cek panjang tweet, tambah nomor, trim jika perlu
      ↓
Kirim ke Telegram satu per satu
```

## ⚙️ Kustomisasi

### Ganti Model Groq
Di `thread_generator.py`, ubah:
```python
model="llama-3.3-70b-versatile"
# Pilihan lain:
# "llama-3.1-70b-versatile"  
# "mixtral-8x7b-32768"
# "gemma2-9b-it"
```

### Ganti Bahasa Thread
Di method `create_thread_prompt()`, ubah instruksi bahasa sesuai kebutuhan.

### Tambah Sub-pages yang Di-scrape
Di `WebScraper.deep_scrape()`, ubah:
```python
for link in main_data.get('internal_links', [])[:5]:  # Default 3
```

## 🛠️ Troubleshooting

| Error | Solusi |
|-------|--------|
| `TELEGRAM_BOT_TOKEN tidak ditemukan` | Cek file .env |
| `GROQ_API_KEY tidak ditemukan` | Cek file .env |
| `Tidak bisa mengakses website` | Cek koneksi & URL valid |
| `Konten website terlalu sedikit` | Coba URL halaman docs/about |
| Thread terlalu pendek | Website mungkin blokirscraping, coba URL lain |

## 📌 Tips Penggunaan untuk Kontes

1. **Gunakan URL resmi** – Selalu gunakan website resmi project
2. **Coba URL docs** – Jika main page kurang info, coba `docs.project.com`
3. **Review sebelum posting** – Selalu cek dan edit jika perlu sebelum posting
4. **Tambah personal touch** – Tambahkan opini atau insight personal kamu
5. **Timing posting** – Post saat jam ramai untuk engagement maksimal

## 📄 License

MIT License - Bebas digunakan dan dimodifikasi
# webthread
