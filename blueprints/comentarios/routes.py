from flask import Blueprint
from .controllers import ComentariosController

comentarios_bp = Blueprint("comentarios", __name__)
controller = ComentariosController()


@comentarios_bp.route("/jogos/<int:jogo_id>/comentarios", methods=["POST"])
def adicionar(jogo_id):
    return controller.adicionar(jogo_id)


@comentarios_bp.route("/comentarios/<int:comentario_id>/editar", methods=["POST"])
def editar(comentario_id):
    return controller.editar(comentario_id)


@comentarios_bp.route("/comentarios/<int:comentario_id>/excluir", methods=["POST"])
def excluir(comentario_id):
    return controller.excluir(comentario_id)
