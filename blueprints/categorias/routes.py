from flask import request
from . import categorias_bp
from .controllers import CategoriasController

controller = CategoriasController()


@categorias_bp.route("/categorias")
def listar_categorias():
    return controller.listar_categorias()


@categorias_bp.route("/categorias/adicionar", methods=["GET", "POST"])
def adicionar_categoria():
    return controller.adicionar_categoria()


@categorias_bp.route("/categorias/remover/<int:id>", methods=["POST"])
def remover_categoria(id):
    return controller.remover_categoria(id)


@categorias_bp.route("/categorias/editar/<int:id>", methods=["POST"])
def editar_categoria(id):
    return controller.editar_categoria(id)
