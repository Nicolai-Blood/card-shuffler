from flask import Flask, render_template
import RPi.GPIO as GPIO


app = Flask(__name__)



@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")