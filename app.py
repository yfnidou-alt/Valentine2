from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "It works!"

@app.route("/ping")
def ping():
    return "Ping OK"
