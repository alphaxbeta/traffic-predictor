import sqlite3

conn = sqlite3.connect("traffic.db",check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions(
id INTEGER PRIMARY KEY AUTOINCREMENT,
hour INTEGER,
day INTEGER,
temperature REAL,
clouds INTEGER,
rain REAL,
prediction INTEGER
)
""")

conn.commit()