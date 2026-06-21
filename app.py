                                                                                                     
from flask import Flask, redirect, url_for
from blueprints.jogos import jogos_bp
from blueprints.usuarios import usuarios_bp
from blueprints.categorias import categorias_bp
from blueprints.desenvolvedoras import desenvolvedoras_bp
from blueprints.comentarios import comentarios_bp
from extensions import mail
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "chave_secreta_para_mensagens")

app.config["MAIL_SERVER"]   = "smtp.gmail.com"
app.config["MAIL_PORT"]     = 587
app.config["MAIL_USE_TLS"]  = True
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")

mail.init_app(app)

app.register_blueprint(jogos_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(categorias_bp)
app.register_blueprint(desenvolvedoras_bp)
app.register_blueprint(comentarios_bp)

@app.route("/")
def index():
    return redirect(url_for("jogos.index"))

if __name__ == "__main__":
    app.run(debug=True)
