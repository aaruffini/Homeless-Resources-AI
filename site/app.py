from flask import Flask, render_template
import json
import os
from google import genai
from dotenv import load_dotenv
from supabase import create_client, Client
import folium

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", message="Hello from local Python!")

if __name__ == "__main__":

    load_dotenv()
    client = genai.Client()

    supabase: Client = create_client(
        os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_KEY"],
    )
    # read the supabase db
    db_response = (
        supabase.table("Places")
        .select("*")
        .limit(55)
        .execute()
    )

    gemini = genai.Client()
    with open("prompt.txt") as prompt:
        info = prompt.read()

    full_prompt = f" {info} {json.dumps(db_response.data)} "


    user_input = "I practicse catholicism, im homeless and need a place to pray"

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",

        contents= [full_prompt , user_input]
    )
    print(response.text)
    with open("templates/ai_response.html", "w", encoding="utf-8") as file: # w to override, a to append
        for i in response.text:
            file.write(i)

    app.run(debug=False, port=5000)