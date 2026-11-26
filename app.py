from dotenv import load_dotenv
from groq import Groq
import os




load_dotenv() # активация дотевна файлика рядом


token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq) # активация инструмента GROQ



response = client.chat.completions.create(

    model="openai/gpt-oss-20b", # выбор модели
    messages=[{"role":"user", "content":"Расскажи что ты умеешь"}], # тело вопроса
    reasoning_effort='low', # уровень рассуждение 
)

print(response.choices[0].message.content)