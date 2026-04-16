import os
import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (Application, CommandHandler, MessageHandler,
                           filters, ContextTypes, CallbackQueryHandler)
from telegram.constants import ParseMode
from dotenv import load_dotenv
from thread_generator import ThreadGenerator

load_dotenv()
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)
logger = logging.getLogger(__name__)

generator = ThreadGenerator()

WELCOME_MSG = """
🧵 *Twitter Thread Generator — Contest Edition*

Bot ini menganalisis website project secara mendalam dan menulis thread Twitter bergaya *penulis profesional kontes* — bukan template, bukan hype kosong.

*Apa yang bikin beda:*
• Mulai dari masalah industri (bukan langsung jualan)
• Analitis seperti peneliti, bukan marketer
• Struktur arc per tweet: setup → detail → punch line
• Bebas halusinasi — hanya dari data nyata website

*Cara pakai:*
Kirim URL project → pilih bahasa → tunggu hasilnya 🔥

Contoh URL:
`https://uniswap.org`
`https://ethereum.org`
`https://yourproject.io`
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_MSG, parse_mode=ParseMode.MARKDOWN)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("""
📖 *Panduan Bot*

*Commands:*
/start — Memulai bot
/help  — Panduan ini

*Cara kerja:*
1. Kirim URL website project
2. Pilih bahasa (English / Indonesia)
3. Bot scrape website + sub-pages penting
4. Groq AI tulis thread bergaya pemenang kontes
5. Thread siap posting!

*Tips hasil terbaik:*
• Gunakan URL resmi project (bukan artikel berita)
• Jika kurang data, coba URL `/docs` atau `/whitepaper`
• Bot akan scrape hingga 5 halaman sekaligus

*Struktur thread yang dibuat:*
`Hook (masalah industri)` → `Visi besar` → `Komponen utama` → `Ekonomi/mekanisme` → `Roadmap` → `CTA + Links`
""", parse_mode=ParseMode.MARKDOWN)

async def handle_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if not (url.startswith('http://') or url.startswith('https://')):
        await update.message.reply_text(
            "❌ URL tidak valid. Pastikan dimulai dengan `http://` atau `https://`",
            parse_mode=ParseMode.MARKDOWN)
        return

    # Simpan URL, tanya bahasa
    context.user_data['pending_url'] = url

    keyboard = [
        [InlineKeyboardButton("🇬🇧 English", callback_data="lang:english"),
         InlineKeyboardButton("🇮🇩 Bahasa Indonesia", callback_data="lang:indonesia")]
    ]
    await update.message.reply_text(
        f"🌐 URL diterima!\n`{url}`\n\nPilih bahasa thread:",
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # ── Pilihan bahasa ──────────────────────────────────────
    if data.startswith("lang:"):
        lang = data.split(":")[1]
        url = context.user_data.get('pending_url')
        if not url:
            await query.message.reply_text("❌ URL tidak ditemukan. Kirim ulang URL-nya.")
            return
        await _run_generation(query.message, url, lang, context)

    # ── Regenerate ──────────────────────────────────────────
    elif data.startswith("regen:"):
        _, lang, url = data.split(":", 2)
        await _run_generation(query.message, url, lang, context)

async def _run_generation(message, url: str, lang: str, context: ContextTypes.DEFAULT_TYPE):
    lang_label = "🇬🇧 English" if lang == "english" else "🇮🇩 Bahasa Indonesia"

    loading = await message.reply_text(
        f"🔍 *Riset mendalam dimulai...*\n"
        f"📎 `{url}`\n"
        f"🌐 Bahasa: {lang_label}\n\n"
        f"Bot sedang:\n"
        f"• Scraping halaman utama & sub-pages\n"
        f"• Menyusun data riset\n"
        f"• Menulis thread bergaya pemenang kontes\n\n"
        f"⏳ _Mohon tunggu 30–60 detik..._",
        parse_mode=ParseMode.MARKDOWN
    )

    try:
        result = await generator.generate_thread(url, lang)

        await loading.delete()

        if not result['success']:
            await message.reply_text(
                f"❌ *Gagal generate thread*\n\n`{result['error']}`\n\n"
                "Coba dengan URL yang lain atau URL halaman docs/whitepaper project.",
                parse_mode=ParseMode.MARKDOWN)
            return

        # Header info
        await message.reply_text(
            f"✅ *Thread selesai!*\n\n"
            f"📌 Project: *{result['project_name']}*\n"
            f"🧵 Total: *{result['tweet_count']} tweets*\n"
            f"🌐 Bahasa: {lang_label}\n\n"
            f"⬇️ Scroll down untuk membaca thread lengkap:",
            parse_mode=ParseMode.MARKDOWN
        )

        # Kirim setiap tweet
        for tweet in result['tweets']:
            await message.reply_text(tweet, parse_mode=None)
            await asyncio.sleep(0.6)
        # Footer dengan tombol aksi
        keyboard = [
            [InlineKeyboardButton("🔄 Regenerate (EN)", callback_data=f"regen:english:{url}"),
             InlineKeyboardButton("🔄 Regenerate (ID)", callback_data=f"regen:indonesia:{url}")]
        ]
        await message.reply_text(
            "✨ *Thread siap diposting!*\n\n"
            "💡 Tips: Post satu tweet per menit untuk engagement terbaik.",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    except Exception as e:
        logger.error(f"Generation error: {e}", exc_info=True)
        try:
            await loading.delete()
        except Exception:
            pass
        await message.reply_text(
            f"❌ *Terjadi kesalahan*\n\n`{str(e)}`\n\nCoba kirim URL lagi.",
            parse_mode=ParseMode.MARKDOWN)

def _escape_tweet(text: str) -> str:
    """Escape karakter yang merusak Telegram Markdown tapi preserve struktur"""
    # Escape karakter berbahaya kecuali * dan _ yang dipakai markdown
    replacements = [
        ('`', "'"),   # backtick
        ('[', '('),   # square bracket open
        (']', ')'),   # square bracket close
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text

async def handle_non_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Kirimkan URL website project untuk saya buatkan thread-nya!\n\n"
        "Contoh: `https://uniswap.org`",
        parse_mode=ParseMode.MARKDOWN)

def main():
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not token:
        raise ValueError("TELEGRAM_BOT_TOKEN tidak ditemukan di .env")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_handler(MessageHandler(filters.TEXT & filters.Regex(r'https?://\S+'), handle_url))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND & ~filters.Regex(r'https?://\S+'), handle_non_url))

    logger.info("🤖 Bot started — Contest Edition")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
