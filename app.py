from flask import Flask
from jogos import jogos_bp
from dotenv import load_dotenv

load_dotenv()  

app = Flask(__name__)
app.secret_key = "chave_secreta_para_mensagens"
app.register_blueprint(jogos_bp)

if __name__ == "__main__":
    app.run(debug=True)