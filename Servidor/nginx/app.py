from flask import Flask
import os

app = Flask(__name__)

@app.get("/")
def hello():
    return {
        "message": "Hola desde Flask + Gunicorn en Docker",
        "env": os.getenv("APP_ENV", "dev")
    }
