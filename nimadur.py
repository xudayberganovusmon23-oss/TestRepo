import logging
# from http import cookies
# from idlelib import browser

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import yt_dlp
import os

API_TOKEN = '8666713185:AAEwUTkDFaRkIX7m3uHHEWF1dsyx9ezKgCk'
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
# yt-dlp --cookies-from-browser chrome "https://www.instagram.com/p/DaH2s9LsyT4/"
# Audio yuklab olish funksiyasi
def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'audio.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return 'audio.mp3'

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Salom! Menga YouTube yoki Instagram video havolasini yuboring, men sizga audiosini ajratib beraman.")

@dp.message(F.text.startswith(('http', 'https')))
async def handle_url(message: types.Message):
    await message.answer("Yuklanmoqda, kuting...")
    try:
        file_path = download_audio(message.text)
        await message.answer_audio(audio=types.FSInputFile(file_path))
        os.remove(file_path) # Faylni yuborgach o'chirish
    except Exception as e:
        await message.answer(f"Xatolik yuz berdi: {e}")

if __name__ == '__main__':
    dp.run_polling(bot)



