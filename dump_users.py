import sqlite3

def check_users():
    conn = sqlite3.connect('database/greenbet.db')
    cur = conn.cursor()
    cur.execute('SELECT id, pseudo, email, password_hash, length(password_hash) FROM users')
    rows = cur.fetchall()
    for r in rows:
        print(r)
    conn.close()

check_users()
