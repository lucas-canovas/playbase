from flask import request
from . import usuarios_bp
from .controllers import UsuariosController, UsuariosAdminController

controller = UsuariosController()
admin_controller = UsuariosAdminController()


@usuarios_bp.route("/cadastro_usuario", methods=["GET", "POST"])
def cadastro_usuario():
    if request.method == "POST":
        return controller.cadastro_usuario()
    return controller.preparar_cadastro_usuario()


@usuarios_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        return controller.login()
    return controller.preparar_login()


@usuarios_bp.route("/logout")
def logout():
    return controller.logout()


@usuarios_bp.route("/perfil", methods=["GET", "POST"])
def perfil():
    if request.method == "POST":
        return controller.editar_usuario()
    return controller.preparar_edicao_usuario()


@usuarios_bp.route("/esqueci-senha", methods=["GET", "POST"])
def esqueci_senha():
    if request.method == "POST":
        return controller.esqueci_senha()
    return controller.preparar_esqueci_senha()


@usuarios_bp.route("/redefinir-senha/<token>", methods=["GET", "POST"])
def redefinir_senha(token):
    if request.method == "POST":
        return controller.redefinir_senha(token)
    return controller.preparar_redefinir_senha(token)


@usuarios_bp.route("/usuarios")
def listar_usuarios():
    return admin_controller.listar_usuarios()


@usuarios_bp.route("/usuarios/tornar_admin/<email>", methods=["POST"])
def tornar_admin(email):
    return admin_controller.tornar_admin(email)


@usuarios_bp.route("/usuarios/remover_admin/<email>", methods=["POST"])
def remover_admin(email):
    return admin_controller.remover_admin(email)


@usuarios_bp.route("/usuarios/excluir/<email>", methods=["POST"])
def excluir_usuario(email):
    return admin_controller.excluir_usuario(email)
