import sqlite3
import bcrypt
import os 
import logging # Importa o módulo de log

# Importações do Flask
from flask import Flask, request, jsonify 
from flask_cors import CORS 

# Configura o logger do Flask para mostrar mensagens de depuração
logging.basicConfig(level=logging.DEBUG) 

# --- Configuração do Banco de Dados ---
DATABASE = 'users.db' 

def initialize_database():
    """Conecta ao banco de dados e garante que a tabela 'users' exista."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def hash_password(password):
    """Gera o hash da senha usando bcrypt."""
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password_bytes, salt).decode('utf-8')

def register_user(username, password):
    """Registra um novo usuário com uma senha com hash."""
    if not os.path.exists(DATABASE):
        initialize_database()

    hashed_password = hash_password(password)
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", 
                       (username, hashed_password))
        conn.commit()
        print(f"User '{username}' registered successfully with a secure hash.")
        return True
    except sqlite3.IntegrityError:
        print(f"Error: Username '{username}' already exists.") 
        return False
    finally:
        conn.close()

def check_password(username, password):
    """Verifica a senha do usuário contra o hash armazenado."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    record = cursor.fetchone()
    conn.close()

    if record:
        stored_hashed_password = record[0].encode('utf-8')
        password_bytes = password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, stored_hashed_password)
    return False


# --- Configuração do Servidor Flask ---
app = Flask(__name__)

# 🚨 SOLUÇÃO ROBUSTA DE CORS (Permite OPTIONS, Content-Type e porta 4200)
CORS(app, resources={
    r"/login": {
        "origins": "http://localhost:4200",
        "methods": ["GET", "POST", "OPTIONS"], # MÉTODOS explícitos
        "allow_headers": ["Content-Type", "Authorization"] 
    }
})

# --- ROTA DE TESTE (Adicione esta rota) ---
@app.route('/test', methods=['GET'])
def test():
    # Isso deve aparecer no seu navegador, provando que o Flask está rodando o código
    return "Servidor Flask Rodando e Carregando Novo Código!", 200

# --- Rota de Login (COM MANIPULAÇÃO OPTIONS) ---
@app.route('/login', methods=['POST', 'OPTIONS'])
def login():
    """Lida com a requisição POST ou OPTIONS do formulário de login."""
    
    # 🚨 CORREÇÃO DO ERRO 404: Responde com 200 (OK) se for o preflight
    if request.method == 'OPTIONS':
        return jsonify({}), 200 
    
    # --- Lógica POST a partir daqui ---
    print("\n[LOG SERVER] Requisição POST recebida na rota /login.")
    
    data = request.get_json()
    print(f"[LOG SERVER] Dados JSON recebidos: {data}")
    
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"success": False, "message": "Faltando usuário ou senha"}), 400

    is_valid = check_password(username, password)
    
    print(f"[LOG SERVER] Tentativa de login para usuário: {username}. Resultado da validação: {is_valid}")

    if is_valid:
        return jsonify({"success": True, "message": f"Login bem-sucedido! Olá, {username}"}), 200
    else:
        return jsonify({"success": False, "message": "Credenciais inválidas."}), 200

# --- Bloco de Inicialização ---
if __name__ == '__main__':
    initialize_database()
    
    print("--- Secure Registration ---")
    register_user("secure_user", "mysecretpassword123")
    register_user("admin", "superadminpass")
    
    # 🚨 NOVO E ESSENCIAL: Inicia o servidor Flask e o mantém ativo
    print("\n--- Iniciando o Servidor Flask ---")
    # 🚨 MUDANÇA: debug=False para evitar problemas de recarregamento
    app.run(debug=False, port=5000)