import telebot
import random
import time
from datetime import datetime

TOKEN = '8376715969:AAE8MMPKxw-lqIfp_D9Ob6VASW9YV5jH0x0'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот с 10 функциями. Напиши /help, чтобы узнать, что я умею.")

@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
    Я умею:
    /hello - Приветствие
    /fortune - Предсказание дня
    /date = Текущая дата
    /dice - Бросить игральный кубик
    /coin - Бросить монетку (орел/решка)
    /time - Текущее время
    /random - Случайное число от 1 до 100
    /photo - Случайное фото
    /echo - Повторю твое сообщение
    /info - Информация о тебе
    /reverse - Переворачивает текст
    """
    bot.reply_to(message, help_text)

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет, как дела? 👋")

@bot.message_handler(commands=['fortune'])
def send_fortune(message):
    fortunes = [
        "Тебя ждет что-то невероятное!",
        "Сегодня — идеальный день, чтобы начать что-то новое.",
        "Ожидай приятный сюрприз!",
        "Будь внимателен к деталям, и успех не заставит себя ждать.",
        "Не бойся рисковать, тебе повезет!"
    ]
    random_fortune = random.choice(fortunes)
    bot.reply_to(message, f"Вот твое предсказание на сегодня: \n\n✨ {random_fortune} ✨")

@bot.message_handler(commands=['dice'])
def roll_dice(message):
    dice_message = bot.send_dice(message.chat.id)
    time.sleep(4)
    result = dice_message.dice.value
    bot.reply_to(message, f"Выпало число: **{result}**!")

@bot.message_handler(commands=['coin'])
def flip_coin(message):
    result = random.choice(["Орел", "Решка"])
    bot.reply_to(message, f"Монетка подброшена... Выпало: **{result}**!")

@bot.message_handler(commands=['time'])
def get_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    bot.reply_to(message, f"Текущее время: **{current_time}**")

@bot.message_handler(commands=['date'])
def get_date(message):
    today = datetime.now().strftime("%d.%m.%Y")
    bot.reply_to(message, f"Сегодняшняя дата: **{today}**")

@bot.message_handler(commands=['fact'])
def get_fact(message):
    facts = [
        "Пчелы могут летать быстрее, чем человек бегает.",
        "Крокодилы не могут высунуть язык.",
        "Клетки человеческого тела полностью обновляются каждые 7-10 лет.",
        "У кошек 32 мышцы в каждом ухе.",
        "Единственный континент, на котором нет действующих вулканов, это Антарктида."
    ]
    bot.reply_to(message, random.choice(facts))

@bot.message_handler(commands=['random'])
def get_random_number(message):
    random_num = random.randint(1, 100)
    bot.reply_to(message, f"Случайное число от 1 до 100: **{random_num}**")

@bot.message_handler(commands=['photo'])
def send_photo(message):
    photo_url = "https://picsum.photos/200/300"
    bot.send_photo(message.chat.id, photo_url)

@bot.message_handler(commands=['info'])
def get_user_info(message):
    user_id = message.from_user.id
    first_name = message.from_user.first_name
    bot.reply_to(message, f"Ваш ID: `{user_id}`\nВаше имя: **{first_name}**", parse_mode='Markdown')

@bot.message_handler(commands=['reverse'])
def reverse_text(message):
    text = message.text.replace('/reverse ', '', 1)
    reversed_text = text[::-1]
    bot.reply_to(message, reversed_text)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

print("Бот запущен. Напиши /help, чтобы начать.")
bot.polling(none_stop=True)