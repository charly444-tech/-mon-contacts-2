import os
import psycopg2

DATABASE_URL = os.environ.get('DATABASE_URL')

conn = psycopg2.connect(DATABASE_URL)
cur = conn.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS personnes (
        id SERIAL PRIMARY KEY,
        prenom VARCHAR(50) NOT NULL,
        nom VARCHAR(50) NOT NULL,
        telephone VARCHAR(20),
        email VARCHAR(100),
        ville VARCHAR(50)
    )
''')

conn.commit()
cur.close()
conn.close()
print("Base initialisée !")

