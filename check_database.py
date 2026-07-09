import sqlite3

conn = sqlite3.connect("arepop.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM countryinfo LIMIT 5")

countries = cursor.fetchall()

for country in countries:
    print(country)

conn.close()