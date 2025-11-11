import sqlite3

con = sqlite3.connect("todosapp.db")

cursor = con.cursor()

cursor.execute("PRAGMA table_info(users);")
for row in cursor.fetchall():
    print(row)