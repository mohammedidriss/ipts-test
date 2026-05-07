from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", platform_name = "IPTS", year=2026)

@app.route("/about")
def about():
    return "IPTS is a payment platform built with Python."



@app.route("/submit", methods=["POST"])
def submit():
    receiver = request.form.get("receiver")
    amount = request.form.get("amount")
    return f"Payment of ${amount} sent to {receiver}."


if __name__ == "__main__":
    app.run(port=5005, debug=True)