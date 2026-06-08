from flask import Flask, redirect, render_template, request, url_for
import mysql.connector

app = Flask(__name__)


# 1. CONFIGURAÇÃO DA CONEXÃO COM O WAMPSERVER
def conectar_banco():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # O WampServer por padrão vem sem senha (vazio)
        database="cadastro",  # Nome do banco de dados criado no seu script SQL
    )


# 2. ROTA DA PÁGINA INICIAL (Abre a sua tela de login)
@app.route("/")
def home():
    return render_template("index.html")


# 3. ROTA DE VALIDAÇÃO DO LOGIN (Processa o formulário)
@app.route("/login", methods=["POST"])
def validar_login():
    # Captura o que o usuário digitou nos campos 'email' e 'senha' do seu HTML
    email_digitado = request.form.get("email")
    senha_digitada = request.form.get("senha")

    # Abre a conexão com o MySQL do Wamp
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    # Executa a busca no banco de dados
    comando = (
        "SELECT * FROM usuarios_login WHERE email = %s AND senha = %s"
    )
    cursor.execute(comando, (email_digitado, senha_digitada))
    usuario_encontrado = cursor.fetchone()  # Retorna o usuário ou None se não achar

    # Fecha as conexões (importante para não travar o banco)
    cursor.close()
    conexao.close()

    # 4. REGRAS DE DIRECIONAMENTO DO SEU TCC
    if usuario_encontrado:
        # Se o tipo for admin, direciona para a página de administrador
        if usuario_encontrado["tipo"] == "admin":
            # NOTA: Quando seu grupo criar a página do admin, mudaremos isso para um redirecionamento real
            return "<h1>Login Efetuado!</h1><p>Nível: <strong>Administrador</strong>. Direcionando para a página com opção de cadastro...</p>"

        # Se não for admin, cai aqui (usuário comum)
        else:
            # NOTA: Quando seu grupo criar a página comum, mudaremos isso para um redirecionamento real
            return "<h1>Login Efetuado!</h1><p>Nível: <strong>Usuário Comum</strong>. Direcionando para a página SEM opção de cadastro...</p>"

    else:
        # Se o e-mail ou a senha não baterem com o banco de dados
        return "<h1>Erro: E-mail ou senha incorretos!</h1><a href='/'>Voltar para o login</a>"


# 5. INICIALIZAÇÃO O SERVIDOR
if __name__ == "__main__":
    app.run(debug=True)