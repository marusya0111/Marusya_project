import sqlite3
from datetime import datetime

def get_art_today():
    today = datetime.today()
    moth_day = today.strftime("%A")