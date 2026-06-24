from flask import request, render_template
from . import jogos_bp
from .controllers import JogosController

controller = JogosController()


@jogos_bp.route("/")
def index():
    return render_template("pagina_inicial.html")


@jogos_bp.route("/jogos")
def listar_jogos():
    return controller.listar_jogos()


@jogos_bp.route("/cadastrar", methods=["GET", "POST"])
def cadastrar_jogo():
    if request.method == "POST":
        return controller.cadastrar_jogo()
    return controller.preparar_cadastro()


@jogos_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar_jogo(id):
    if request.method == "POST":
        return controller.editar_jogo(id)
    return controller.preparar_edicao(id)


@jogos_bp.route("/excluir/<int:id>", methods=["POST"])
def excluir_jogo(id):
    return controller.remover_jogo(id)




@jogos_bp.route("/jogos/buscar")
def buscar_jogos():
    return controller.buscar_jogos()


@jogos_bp.route("/moderacao")
def moderacao():
    return controller.preparar_moderacao()


@jogos_bp.route("/moderacao/jogo/<int:id>/<status>", methods=["POST"])
def moderar_jogo(id, status):
    return controller.moderar_jogo(id, status)


@jogos_bp.route("/contato")
def contato():
    return render_template("contato.html")
