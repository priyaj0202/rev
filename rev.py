from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    user_input = request.args.get("name", "")
    # ❌ Vulnerable: directly embedding user input into HTML
    return f"<h1>Hello {user_input}</h1>"
