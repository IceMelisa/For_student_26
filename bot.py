import telebot
from dotenv import load_dotenv
from groq import Groq
import os


load_dotenv()

bot = telebot.TeleBot(os.getenv("TOKEN_BOT"))
token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq) # активация инструмента GROQ

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Привет, я твой AI бот!")





@bot.message_handler(content_types=["text"])
def chat(message):
    text = message.text

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b", # выбор модели
        messages=[{"role":"user", "content":text}], # тело вопроса
        reasoning_effort='low', # уровень рассуждение 
    )       


    answer = response.choices[0].message.content



    bot.send_message(message.chat.id, answer)


bot.infinity_polling()