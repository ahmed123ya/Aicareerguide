import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Set GEMINI_API_KEY in your .env file")

# Configure Gemini
genai.configure(api_key=API_KEY)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Collect form data
        answers = "\n".join(f"{k}: {v}" for k, v in request.form.items())

        # Build prompt
        prompt = (
            f"You are an AI Career Advisor for IT learners.\n"
            f"User answers:\n{answers}\n"
            f"Provide:\n"
            "1. A career path suggestion\n"
            "2. Recommended skills/tools\n"
            "3. Learning platforms\n"
            "4. A beginner project idea\n"
        )

        try:
            model = genai.GenerativeModel("gemini-1.5-flash")
            response = model.generate_content(prompt)
            recommendation = response.text.strip()
        except Exception as e:
            recommendation = f"Error: {e}"

        return render_template("index.html", recommendation=recommendation)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
