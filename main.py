from flask import Flask, render_template, request
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    mode = "low"

    if request.method == "POST":

        text = request.form.get("quest")
        mode = request.form.get("mode", "low")

        if mode not in ["low", "medium", "high"]:
            mode = "low"

        print("Выбранный режим:", mode)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": text}
            ],
            reasoning_effort=mode
        )

        answer = response.choices[0].message.content

    return render_template(
        "index.html",
        answer=answer,
        mode=mode
    )


app.run(debug=True)