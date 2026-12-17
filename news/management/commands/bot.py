# from django.core.management import BaseCommand
# from telegram import Update
# from telegram.ext import Updater, CommandHandler, CallbackContext
#
# import news
# from news.models import Blog
#
# BOT_TOKEN = ''
#
#
# def blog(update: Update, context: CallbackContext):
#     blogs = Blog.objects.all()
#
#     for blog in blogs:
#         text = f"""
#         {blog.title}
#         {blog.category}
#         {blog.image}
#
#         📅{blog.date}
#         """
#
#         with open(blog.image.path, 'rb') as photo:
#             update.message.reply_photo(
#                 photo=photo,
#                 caption=text
#             )
#
#
# def start(update: Update, context: CallbackContext):
#     update.message.reply_text(
#         "Hello\n\n"
#         "Send the /news command to continue."
#     )
#
# def run_bot():
#     updater = Updater(
#         BOT_TOKEN,
#         use_context=True
#     )
#
#
#     dp = updater.dispatcher
#
#     dp.add_handler(CommandHandler("start", start))
#     dp.add_handler(CommandHandler("news", blog))
#
#     updater.start_polling()
#     updater.idle()
#
#
# class Command(BaseCommand):
#     help = "Command to run"
#
#     def handle(self, *args, **kwargs):
#         self.stdout.write(
#             self.style.SUCCESS(
#                 "Bot started successfully"
#             )
#         )
#         run_bot()




##########
# versiyada xatolik ketgani uchun async da yozilgan code
import os
from dotenv import load_dotenv
from asgiref.sync import sync_to_async
from django.core.management import BaseCommand
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from news.models import Blog, BlogIndex4

load_dotenv()
BOT_TOKEN = os.environ.get('BOT_TOKEN')


async def blog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    blogs = await sync_to_async(list)(Blog.objects.all()[:4])

    for b in blogs:
        text = f"{b.title}\nKategoriya: {b.category}\n📅 {b.date}"
        try:
            with open(b.image.path, 'rb') as photo:
                await update.message.reply_photo(
                    photo=photo,
                    caption=text
                )
        except Exception as e:
            print(f"Rasm yuborishda xato ({b.title}):", e)
            await update.message.reply_text(text)

    await blogIndex4(update, context)   # agar shuni koment qisam, newslarni aloxida chiqadigan qisa boladi


async def blogIndex4(update: Update, context: ContextTypes.DEFAULT_TYPE):
    blogIndex4 = await sync_to_async(list)(BlogIndex4.objects.all()[:4])

    for b in blogIndex4:
        text = f"{b.title}\nKategoriya: {b.category}\n📅 {b.date}"
        try:
            with open(b.image.path, 'rb') as photo:
                await update.message.reply_photo(
                    photo=photo,
                    caption=text
                )
        except Exception as e:
            print(f"Rasm yuborishda xato ({b.title}):", e)
            await update.message.reply_text(text)




async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello\n\nSend the /news command to continue."
    )


def run_bot():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("news", blog))
    app.add_handler(CommandHandler("news4", blogIndex4))

    app.run_polling()


class Command(BaseCommand):
    help = "Command to run"

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS("Bot started successfully"))
        run_bot()