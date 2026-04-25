from telegram import Update, ReplyKeyboardMarkup, BotCommand
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp
import os

BOT_TOKEN = "8659849542:AAHLwsMRm6yBKwuzLeKlMINxmo7N5Lr8cVc"

# ===== UI MENU =====
keyboard = [
    ["📥 Download Video", "🎵 Download Audio"],
    ["ℹ️ Help", "⚙️ About"]
]

markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# ===== START =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 Welcome to Ultimate Downloader Bot\n\nSend TikTok / YouTube / Facebook link 📥",
        reply_markup=markup
    )

# ===== HELP =====
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 শুধু TikTok / YouTube / Facebook link পাঠাও\nBot automatically download করবে 🔥"
    )

# ===== ABOUT =====
async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Ultimate Downloader Bot\nMade for video & audio download"
    )

# ===== DOWNLOAD FUNCTION =====
async def download(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    # simple validation
    if not ("youtube.com" in url or "youtu.be" in url or "tiktok.com" in url or "facebook.com" in url):
        await update.message.reply_text("❌ Invalid link")
        return

    await update.message.reply_text("⏳ Downloading... please wait")

    ydl_opts = {
        "outtmpl": "video.%(ext)s",
        "format": "mp4"
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        for file in os.listdir():
            if file.startswith("video"):
                await update.message.reply_video(video=open(file, "rb"))
                os.remove(file)
                break

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

# ===== AUDIO DOWNLOAD (simple trigger) =====
async def audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    await update.message.reply_text("⏳ Downloading audio...")

    ydl_opts = {
        "outtmpl": "audio.%(ext)s",
        "format": "bestaudio"
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        for file in os.listdir():
            if file.startswith("audio"):
                await update.message.reply_audio(audio=open(file, "rb"))
                os.remove(file)
                break

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

# ===== BOT SETUP =====
app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("about", about))

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, audio))

print("Bot running...")
app.run_polling()
