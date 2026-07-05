import sqlite3
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)
db_name = 'examen.db'

def inicializar_base_de_datos():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS EXAMEN_USERS
                 (USERNAME TEXT PRIMARY KEY NOT NULL,
                  PASSWORD_HASH TEXT NOT NULL);''')
    conn.commit()

    integrantes = {
        'MATIAS_DUARTE': 'Duarte2026*',
        'TRINIDAD_PALMA': 'Palma2026*',
        'ANTONELLA_BASUALTO': 'Basualto2026*',
        'RODOLFO_SILVA': 'Silva2026*'
    }


    for user, password in integrantes.items():
        hash_value = hashlib.sha256(password.encode()).hexdigest()
        try:
            c.execute("INSERT INTO EXAMEN_USERS (USERNAME, PASSWORD_HASH) VALUES (?, ?)", (user, hash_value))
            print(f"[+] Integrante {user} registrado con hash: {hash_value}")
        except sqlite3.IntegrityError:
            pass 
            
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return 'Servidor del Examen - Item 3 Operacional en Puerto 5800'

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if not username or not password:
        return "Faltan parametros", 400

    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("SELECT PASSWORD_HASH FROM EXAMEN_USERS WHERE USERNAME = ?", (username,))
    record = c.fetchone()
    conn.close()

    if record:
        input_hash = hashlib.sha256(password.encode()).hexdigest()
        if record[0] == input_hash:
            return f"Login exitoso para {username}"
    
    return "Credenciales Invalidas", 401

if __name__ == '__main__':
    inicializar_base_de_datos()
    app.run(host='0.0.0.0', port=5800)