
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        question = request.form["question"]

        # Process the question and generate a response
        result = {
            "answer": "This is a sample answer.",
            "source": "Sample FAQ",
            "mode": "faq"
        }

        return render_template("index.html", question=question, result=result)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
