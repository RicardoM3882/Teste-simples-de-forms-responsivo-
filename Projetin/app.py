import json
import os
from flask import Flask, render_template, request, flash, redirect, url_for
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui_bem_forte'

JSON_FILE = 'usuarios.json'

def ler_dados_json():
    if not os.path.exists(JSON_FILE):
        return []
    try:
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            if os.path.getsize(JSON_FILE) == 0:
                return []
            return json.load(f)
    except (IOError, json.JSONDecodeError):
        return []

def escrever_dados_json(dados):
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome_completo')
    email = request.form.get('email_usuario')
    senha = request.form.get('senha_usuario')
    data_nasc = request.form.get('data_nascimento')

    if not nome or not email or not senha or not data_nasc:
        flash('Todos os campos são obrigatórios!', 'danger')
        return redirect(url_for('index'))

    if len(senha) < 8:
        flash('A senha deve ter pelo menos 8 caracteres.', 'warning')
        return redirect(url_for('index'))
    
    usuarios = ler_dados_json()

    if any(usuario['email'] == email for usuario in usuarios):
        flash('Este e-mail já está cadastrado. Tente outro.', 'danger')
        return redirect(url_for('index'))

    novo_id = usuarios[-1]['id'] + 1 if usuarios else 1
    
    senha_hash = generate_password_hash(senha)

    novo_usuario = {
        'id': novo_id,
        'nome': nome,
        'email': email,
        'senha_hash': senha_hash,
        'data_nasc': data_nasc
    }

    usuarios.append(novo_usuario)
    escrever_dados_json(usuarios)

    flash(f'Cadastro de {nome} realizado com sucesso!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)