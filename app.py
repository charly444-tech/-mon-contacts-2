import os
import psycopg2
from flask import Flask, request, redirect

app = Flask(__name__)

DATABASE_URL = os.environ.get('DATABASE_URL')

def get_db_connection():
    conn = psycopg2.connect(DATABASE_URL)
    return conn

# ✅ init_db doit être APRÈS get_db_connection
def init_db():
    conn = get_db_connection()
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

# ✅ Appeler init_db APRÈS sa définition
init_db()

# ... reste du code (HTML, routes, etc.)


HTML_HEADER = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { font-family: Arial; padding: 20px; background: #f5f5f5; max-width: 800px; margin: 0 auto; }
        h1 { color: #333; text-align: center; }
        .form-container { background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #555; }
        input[type="text"] { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; font-size: 16px; box-sizing: border-box; }
        button[type="submit"] { background: #4CAF50; color: white; padding: 12px 30px; border: none; border-radius: 5px; font-size: 16px; cursor: pointer; width: 100%; }
        table { width: 100%; background: white; border-collapse: collapse; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #4CAF50; color: white; }
    </style>
</head>
<body>
    <h1>📱 Mes Contacts</h1>
    <div class="form-container">
        <h2>Ajouter un contact</h2>
        <form action="/ajouter" method="POST">
            <div class="form-group"><label>Prénom :</label><input type="text" name="prenom" required></div>
            <div class="form-group"><label>Nom :</label><input type="text" name="nom" required></div>
            <div class="form-group"><label>Téléphone :</label><input type="text" name="telephone"></div>
            <div class="form-group"><label>Email :</label><input type="text" name="email"></div>
            <div class="form-group"><label>Ville :</label><input type="text" name="ville"></div>
            <button type="submit">Ajouter le contact</button>
        </form>
    </div>
    <h2>Liste des contacts</h2>
    <table>
        <tr><th>ID</th><th>Prénom</th><th>Nom</th><th>Téléphone</th><th>Email</th><th>Ville</th></tr>
"""

HTML_FOOTER = """
    </table>
</body>
</html>
"""

@app.route('/')
def home():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM personnes ORDER BY id DESC')
    contacts = cur.fetchall()
    cur.close()
    conn.close()
    
    rows = ""
    for contact in contacts:
        rows += f"<tr><td>{contact[0]}</td><td>{contact[1]}</td><td>{contact[2]}</td><td>{contact[3] or '-'}</td><td>{contact[4] or '-'}</td><td>{contact[5] or '-'}</td></tr>"
    
    return HTML_HEADER + rows + HTML_FOOTER

@app.route('/ajouter', methods=['POST'])
def ajouter():
    prenom = request.form['prenom']
    nom = request.form['nom']
    telephone = request.form.get('telephone', '')
    email = request.form.get('email', '')
    ville = request.form.get('ville', '')
    
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO personnes (prenom, nom, telephone, email, ville) VALUES (%s, %s, %s, %s, %s)", (prenom, nom, telephone, email, ville))
    conn.commit()
    cur.close()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run()

