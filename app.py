import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(service="orders", version=os.getenv("APP_VERSION", "dev"))

@app.get("/health")
def health():
    return jsonify(status="ok")
