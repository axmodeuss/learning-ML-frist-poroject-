import sqlite3
from scraper import country_info

conn = sqlite3.connect("arepop.db")

cursor = conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS countryinfo(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT,
                   capital TEXT,
                   population INTEGER,
                   area REAL
               )
               """)
cursor.executemany(
    """
    INSERT INTO countryinfo(name, capital, population, area)
    VALUES (?, ?, ?, ?)
    """,
    country_info
)

conn.commit()
conn.close()