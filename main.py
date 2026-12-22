from flask import Flask, render_template, request, session
from dotenv import load_dotenv
from groq import Groq
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)

app = Flask(__name__)
app.secret_key = os.getenv("Fl_Se", "for_stud")

with open('rules.txt', "r", encoding='utf-8') as files:
    rules = files.read()

# деление по абзацам как в книге 
variable = []
for part in re.split(r"\n\s*\n", rules):
    if part.strip():
        variable.append(part.strip())

print("Загружено правил:", len(variable))

# \w+ чтобы видеть ЦИФРЫ
vectorizes = TfidfVectorizer(token_pattern=r"\w+")
base_of_rules = vectorizes.fit_transform(variable)


def sear_rules(quest):
    quest_of_vector = vectorizes.transform([quest])
    similitares = cosine_similarity(quest_of_vector, base_of_rules)[0]
    bs_index = similitares.argmax()
    #    Учет цифр пробелов и строк
    if similitares[bs_index] < 0.15:
        return ""

    return variable[bs_index]


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    mode = "low"
    history = session.get("history", [])
    name = session.get("name", "")

    if request.method == "POST":
        text = request.form.get("quest", "")
        mode = request.form.get("mode", "low")
        role = request.form.get("role")

        if role == 'programming':
            context = 'Ты профессиональный программист. '
        elif role == "language":
            context = 'Ты профессор языков. '
        elif role == "idea":
            context = 'Ты креатор идей. '
        elif role == "teacher":
            context = 'Ты профессор. '
        else:
            context = 'Ты полезный помощник. '

        if text.lower().startswith("меня зовут "):
            name = text[11:].strip()
            session["name"] = name

        if name:
            context += f"Пользователя зовут {name}. "

        # поиск
        rule = sear_rules(text)
        print("Найдено:", rule)

        prompt = context
        if rule:
            prompt += "Если вопрос о правилах, используй это: " + rule + ". "
        prompt += "Вопрос: " + text

        if mode not in ["low", "medium", "high"]:
            mode = "low"

        history.append({"role": "user", "content": prompt})

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=history,
            reasoning_effort=mode
        )

        answer = response.choices[0].message.content

        history[-1] = {"role": "user", "content": text}
        history.append({"role": "assistant", "content": answer})
        session["history"] = history[-4:]

    return render_template("index.html", answer=answer, mode=mode, name=name)


if __name__ == "__main__":
    app.run(debug=True)