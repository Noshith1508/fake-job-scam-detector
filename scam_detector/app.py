"""
Fake Job / Internship Scam Detector - Flask Web App
-----------------------------------------------------
Run with: python app.py
Then open http://localhost:5000 in your browser.
"""

from flask import Flask, render_template, request
from detector import analyze_posting

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    posting_text = ""

    if request.method == "POST":
        posting_text = request.form.get("posting_text", "")
        result = analyze_posting(posting_text)

    return render_template("index.html", result=result, posting_text=posting_text)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
