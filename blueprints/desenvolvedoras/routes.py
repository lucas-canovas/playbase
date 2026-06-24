from flask import request
from . import desenvolvedoras_bp
from .controllers import DesenvolvedoraController

controller = DesenvolvedoraController()


@desenvolvedoras_bp.route("/desenvolvedoras")
def listar_desenvolvedoras():
    return controller.listar_desenvolvedoras()


@desenvolvedoras_bp.route("/desenvolvedoras/cadastrar", methods=["POST"])
def cadastrar_desenvolvedora():
    return controller.cadastrar_desenvolvedora()


@desenvolvedoras_bp.route("/desenvolvedoras/editar/<int:id>", methods=["POST"])
def editar_desenvolvedora(id):
    return controller.editar_desenvolvedora(id)


@desenvolvedoras_bp.route("/desenvolvedoras/excluir/<int:id>", methods=["POST"])
def excluir_desenvolvedora(id):
    return controller.remover_desenvolvedora(id)
