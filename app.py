import os
import sqlite3
from datetime import datetime
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")
DB_NAME = os.getenv("DATABASE_PATH", "banco.db")
init_db()

if __name__ == "__main__":
    app.run(debug=True)