import sqlite3
from ics import Calendar
import os

# --- Load ICS File ---
with open("darren.sng@pixta.co.jp.ics", "r", encoding="utf-8") as f:
    calendar = Calendar(f.read())

# --- Create SQLite DB and Table ---
conn = sqlite3.connect("schedule.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS calendar_events (
    uid TEXT PRIMARY KEY,
    title TEXT,
    start TEXT,
    end TEXT,
    location TEXT,
    description TEXT
)
""")

# --- Insert Events into Single Table ---
for event in calendar.events:
    cursor.execute("""
        INSERT OR REPLACE INTO calendar_events (uid, title, start, end, location, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        event.uid,
        event.name,
        event.begin.isoformat() if event.begin else None,
        event.end.isoformat() if event.end else None,
        event.location,
        event.description
    ))

conn.commit()
conn.close()
print("✅ All events stored in a single table 'calendar_events'.")
