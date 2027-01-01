""" Database functions for the roommate status app """

import sqlite3


from datetime import datetime

DB_PATH = "status.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS status(status, location, time, reason)")
    conn.commit()
    conn.close()

def set_status(status, location, reason):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    saved_time = datetime.now().isoformat(timespec="seconds")
    cur.execute("""INSERT INTO status (status, location, time, reason)
                VALUES (?, ?, ?, ?)""", (status, location, saved_time, reason))
    conn.commit()
    conn.close()
    return saved_time

def check_status():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""SELECT status, location, time, reason FROM status
                ORDER BY time DESC
                LIMIT 1""")
    row = cur.fetchone()
    conn.close()
    return row
