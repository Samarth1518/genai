from flask import Flask, render_template, request
import pdfplumber

app = Flask(__name__)

@app.route('/')
def home():

    return render_template("index.html")

@app.route('/summarize', methods=['POST'])
def summarize():

    file = request.files['pdf']

    file_path = "uploaded.pdf"

    file.save(file_path)

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    summary = text[:1000]

    return render_template(
        "index.html",
        summary=summary
    )

if __name__ == "__main__":

    import os

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port
    )