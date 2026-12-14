from flask import Flask, render_template
import json
import os
from google import genai
from dotenv import load_dotenv
from supabase import create_client, Client
import folium
from flask import Flask, render_template, request
from map_generator import generate_map

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", message="Hello from local Python!")

if __name__ == "__main__":

    load_dotenv()   # do not commit dotnev
    client = genai.Client() # calls gemini

    supabase: Client = create_client(
        os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_KEY"],
    )
    @app.route("/")
    def index():
        return render_template(index.html)

    @app.route("/search", methods=["POST"])
    def search():
        user_input = request.form.get("q")
        if not user_input:
            return render_template(index.html)
        else:
            render_template("loading.html")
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
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",

                contents=[full_prompt, user_input]
            )
            print(response.text)
            with open("templates/ai_response.json", "w", encoding="utf-8") as file:  # w to override, a to append
                for i in response.text:
                    file.write(i)

            generate_map()
            return render_template("map.html")




    app.run(debug=False, port=5000)