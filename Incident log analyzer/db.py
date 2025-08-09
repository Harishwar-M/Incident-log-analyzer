import sqlite3
from pathlib import Path

DB_PATH = Path("incident_logs.db")

def get_conn():
    return sqlite3.connect(DB_PATH)

def create_tables():
    conn = get_conn()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            ip TEXT NOT NULL,
            username TEXT,
            event_type TEXT NOT NULL,
            details TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_incident(timestamp, ip, username, event_type, details):
    conn = get_conn()
    conn.execute("""
        INSERT INTO incidents (timestamp, ip, username, event_type, details)
        VALUES (?, ?, ?, ?, ?)
    """, (timestamp, ip, username, event_type, details))
    conn.commit()
    conn.close()

def fetch_all_incidents():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM incidents ORDER BY timestamp DESC").fetchall()
    conn.close()
    return rows

def search_by_ip(ip):
    conn = get_conn()
    rows = conn.execute("SELECT * FROM incidents WHERE ip = ?", (ip,)).fetchall()
    conn.close()
    return rows
