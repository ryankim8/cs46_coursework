import sqlite3

con = sqlite3.connect('twitter_clone.db')
cur = con.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        age INTEGER NOT NULL
    )
''')

cur.execute('''
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        message TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        sender_id INTEGER NOT NULL,
        FOREIGN KEY (sender_id) REFERENCES users(id)
    )
''')

cur.execute("INSERT OR IGNORE INTO users (username, password, age) VALUES ('alice', 'password123', 25)")
cur.execute("INSERT OR IGNORE INTO users (username, password, age) VALUES ('bob', 'securepass', 30)")
cur.execute("INSERT OR IGNORE INTO users (username, password, age) VALUES ('carol', 'mypassword', 22)")

cur.execute("INSERT INTO messages (message, created_at, sender_id) VALUES ('Hello world!', '2024-04-01 10:00:00', 1)")
cur.execute("INSERT INTO messages (message, created_at, sender_id) VALUES ('FastAPI is fun.', '2024-04-02 12:30:00', 2)")
cur.execute("INSERT INTO messages (message, created_at, sender_id) VALUES ('Learning SQLite today!', '2024-04-03 09:15:00', 3)")

con.commit()
con.close()

print("Database created!")