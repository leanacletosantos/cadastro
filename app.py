from flask import Flask, render_template

# Inicializa o aplicativo Flask
app = Flask(__name__)

# Define a rota principal (página inicial)
@app.route("/")
def home():
    return render_template('index.html')

# Garante que o servidor só rode se o arquivo for executado diretamente
if __name__ == "__main__":
    app.run(debug=True)