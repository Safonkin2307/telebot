import telebot
import random
import time
from config import TOKEN1

# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot(TOKEN1)
advise = ["откажитесь от пластиковых пакетов: переходите на многоразовые сумки", "Сдавайте пластик, металлы и бумагу"]
missions = ["Избавьтесь от пластиковых пакетов в вашем доме","Выключите воду которая вам сейчас не нужна"]
last_mission_time = {}
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой бот Для экологии. Напиши что-нибудь! Ддя помощи введи /help")

@bot.message_handler(commands=['help'])
def send_he(message):
    bot.reply_to(message, "Список команд: /start , /advise")

@bot.message_handler(commands=['advise'])
def send_advise(message):
    bot.reply_to(message, f"{random.choice(advise)}")

@bot.message_handler(commands=['mission'])
def send_mission(message):
    user_id = message.from_user.id
    current_time = time.time()
    if user_id in last_mission_time and current_time - last_mission_time[user_id] < 24 * 3600:
        bot.reply_to(message, "Вы уже получили миссию. Попробуйте снова через 24 часа.")
    else:
        mission = random.choice(missions)
        bot.reply_to(message, f"Ваша миссия: {mission}")
        last_mission_time[user_id] = current_time
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()