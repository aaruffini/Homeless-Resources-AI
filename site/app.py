from flask import Flask, render_template
import json
import os
from google import genai
from dotenv import load_dotenv
from supabase import create_client, Client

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

    db_response = (
        supabase.table("Places")
        .select("*")
        .limit(55)
        .execute()
    )

    gemini = genai.Client()

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Here is data from my database:\n{json.dumps(db_response.data)}\n\nSummarize what is in here.",

    )

    print(response.text)
    app.run(debug=False, port=5000)