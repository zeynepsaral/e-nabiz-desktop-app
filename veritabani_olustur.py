import sqlite3

conn = sqlite3.connect("kullanicilar.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS kullanicilar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tc TEXT UNIQUE NOT NULL,
        ad TEXT NOT NULL,
        soyad TEXT NOT NULL,
        telefon TEXT,
        sifre TEXT NOT NULL,
        boy REAL,
        kilo REAL
    )
""")

conn.commit()
conn.close()
print("Veritabanı başarıyla oluşturuldu.")
