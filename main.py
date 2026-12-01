from flask import Flask, render_template, request
from dotenv import load_dotenv
from groq import Groq
import os


load_dotenv() # активация дотевна файлика рядом
token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq) # активация инструмента GROQ

app = Flask(__name__)



@app.route("/", methods=['GET',"POST"])
def home():
   
    answer = ""
    if request.method == "POST":
        text = request.form.get("quest")
        response = client.chat.completions.create(
        
                model="openai/gpt-oss-20b", # выбор модели
                messages=[{"role":"user", "content":text}], # тело вопроса
                reasoning_effort='low', # уровень рассуждение 
            )
        answer = response.choices[0].message.content
    return render_template("index.html", answer = answer)
   
app.run(debug=True)


print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")
print("У ВАС ЭТО ЕСТЬ ?")