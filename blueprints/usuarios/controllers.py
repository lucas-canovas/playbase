from flask import render_template, request, redirect, url_for, flash, session, current_app
from .dao import UsuarioDAO
from .models import Usuario, UsuarioComum, UsuarioAdministrador
from extensions import mail
from flask_mail import Message
import os
import time
import secrets
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash


class UsuariosController:

    def __init__(self):
        self.__dao = UsuarioDAO()

    def preparar_cadastro_usuario(self):
        return render_template("cadastro.html")

    def cadastro_usuario(self):
        nome = request.form.get("nome")
        email = request.form.get("email")
        senha = request.form.get("senha")
        confirmar_senha = request.form.get("confirmar_senha")
        arquivo = request.files.get("foto")

        if not all([nome, email, senha]):
            flash("Preencha usuário, nome e senha.", "error")
            return redirect(url_for("usuarios.cadastro_usuario"))

        if senha != confirmar_senha:
            flash("Senhas diferentes informadas!", "error")
            return redirect(url_for("usuarios.cadastro_usuario"))

        caminho_foto = "static/uploads/usuarios/default.png"
        if arquivo and arquivo.filename != "":
            nome_arquivo = str(time.time()) + "_" + secure_filename(arquivo.filename)
            caminho = os.path.join("static/uploads/usuarios", nome_arquivo)
            arquivo.save(caminho)
            caminho_foto = caminho

        senha_hash = generate_password_hash(senha)
        novo_usuario = UsuarioComum(nome, email, senha_hash, foto=caminho_foto)
        status = self.__dao.adicionar_usuario(novo_usuario)

        if status is True:
            flash(f"{nome}, seu cadastro foi realizado com sucesso!", "success")
        elif status == "email":
            flash("Email já cadastrado!", "error")
        else:
            flash("Erro no cadastro do usuário!", "error")

        return redirect(url_for("usuarios.cadastro_usuario"))

    def preparar_login(self):
        return render_template("login.html")

    def login(self):
        email = request.form.get("email")
        senha = request.form.get("senha")

        usuario_temp = UsuarioComum(nome="temp", email=email, senha=senha)
        status = self.__dao.verificar_login(usuario_temp)
        usuario = self.__dao.buscar_usuario(email)

        if status is None:
            flash("Email não cadastrado!", "error")
            return self.preparar_login()
        elif status == "senhaErrada":
            flash("Senha incorreta!", "error")
            return redirect(url_for("usuarios.login"))

        if usuario.get("is_admin"):
            session["tipo"] = True

        session["usuarioLogado"] = usuario["nome"]
        session["fotoUsuario"] = usuario["foto"]
        session["usuarioLogadoEmail"] = usuario["email"]

        flash(f"{usuario['nome']}, login realizado com sucesso!", "success")
        return redirect(url_for("jogos.listar_jogos"))

    def logout(self):
        session.clear()
        flash("Logout realizado com sucesso!", "success")
        return redirect(url_for("usuarios.login"))

    def preparar_edicao_usuario(self):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))
        email = session.get("usuarioLogadoEmail")
        usuario = self.__dao.buscar_usuario(email)
        return render_template("perfil.html", usuario=usuario)

    def editar_usuario(self):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))
        email = session.get("usuarioLogadoEmail")
        nome = request.form.get("nome")
        senha = request.form.get("senha")
        confirmar = request.form.get("confirmar")
        arquivo = request.files.get("foto")
        usuario = self.__dao.buscar_usuario(email)
        caminho_foto = usuario["foto"]

        if arquivo and arquivo.filename != "":
            nome_arquivo = str(time.time()) + "_" + secure_filename(arquivo.filename)
            caminho = os.path.join("static/uploads/usuarios", nome_arquivo)
            arquivo.save(caminho)
            caminho_foto = caminho

        if senha:
            if senha != confirmar:
                flash("Senhas não coincidem!", "error")
                return redirect(url_for("usuarios.perfil"))
            senha = generate_password_hash(senha)
        else:
            senha = usuario["senha"]

        if not nome:
            flash("Nome não pode ser vazio!", "error")
            return redirect(url_for("usuarios.perfil"))

        self.__dao.atualizar_usuario(nome, senha, caminho_foto, email)
        session["usuarioLogado"] = nome
        session["fotoUsuario"] = caminho_foto
        flash("Perfil atualizado com sucesso!", "success")
        return redirect(url_for("usuarios.perfil"))

    def preparar_esqueci_senha(self):
        return render_template("esqueci_senha.html")

    def esqueci_senha(self):
        email = request.form.get("email", "").strip()
        usuario = self.__dao.buscar_usuario(email)

        if usuario:
            token = secrets.token_urlsafe(32)
            self.__dao.salvar_token_reset(email, token)
            link = url_for("usuarios.redefinir_senha", token=token, _external=True)

            msg = Message(
                subject="PlayBase — Redefinição de senha",
                sender=current_app.config["MAIL_USERNAME"],
                recipients=[email]
            )
            msg.html = f"""
            <div style="font-family:sans-serif;max-width:480px;margin:0 auto;background:#141414;
                        color:#efefef;border-radius:12px;padding:36px;border:1px solid #252525;">
                <h2 style="color:#00FF66;margin-bottom:8px;letter-spacing:-0.02em;">PLAYBASE</h2>
                <p style="color:#808080;font-size:14px;margin-bottom:24px;">Recuperação de senha</p>
                <p>Olá, <strong>{usuario['nome']}</strong>!</p>
                <p style="margin-top:12px;color:#aaa;">
                    Recebemos uma solicitação para redefinir a senha da sua conta.
                    Clique no botão abaixo para criar uma nova senha.
                    Este link expira em <strong style="color:#efefef;">30 minutos</strong>.
                </p>
                <a href="{link}"
                   style="display:inline-block;margin-top:28px;padding:13px 28px;
                          background:#00FF66;color:#000;border-radius:8px;
                          font-weight:700;text-decoration:none;letter-spacing:0.05em;
                          font-size:14px;text-transform:uppercase;">
                    Redefinir senha
                </a>
                <p style="margin-top:28px;font-size:12px;color:#555;">
                    Se você não solicitou isso, ignore este email. Sua senha não será alterada.
                </p>
            </div>
            """
            mail.send(msg)

        flash("Se este email estiver cadastrado, você receberá um link em instantes.", "info")
        return redirect(url_for("usuarios.esqueci_senha"))

    def preparar_redefinir_senha(self, token):
        usuario = self.__dao.buscar_usuario_por_token(token)
        if not usuario:
            flash("Link inválido ou expirado.", "error")
            return redirect(url_for("usuarios.login"))
        return render_template("redefinir_senha.html", token=token)

    def redefinir_senha(self, token):
        usuario = self.__dao.buscar_usuario_por_token(token)
        if not usuario:
            flash("Link inválido ou expirado.", "error")
            return redirect(url_for("usuarios.login"))

        nova_senha = request.form.get("senha")
        confirmar = request.form.get("confirmar")

        if not nova_senha or nova_senha != confirmar:
            flash("As senhas não coincidem!", "error")
            return redirect(url_for("usuarios.redefinir_senha", token=token))

        if len(nova_senha) < 6:
            flash("A senha deve ter pelo menos 6 caracteres.", "error")
            return redirect(url_for("usuarios.redefinir_senha", token=token))

        self.__dao.atualizar_senha(usuario["email"], generate_password_hash(nova_senha))
        flash("Senha redefinida com sucesso! Faça login.", "success")
        return redirect(url_for("usuarios.login"))


class UsuariosAdminController:

    def __init__(self):
        self.__dao = UsuarioDAO()

    def listar_usuarios(self):
        if not session.get("tipo") == 1:
            return render_template("erro.html")
        usuarios = self.__dao.listar_usuarios()
        return render_template("usuarios.html", usuarios=usuarios)

    def tornar_admin(self, email):
        if not session.get("tipo") == 1:
            return render_template("erro.html")
        self.__dao.definir_admin(email, 1)
        flash(f"Usuário {email} agora é administrador!", "success")
        return redirect(url_for("usuarios.listar_usuarios"))

    def remover_admin(self, email):
        if not session.get("tipo") == 1:
            return render_template("erro.html")
        if email == session.get("usuarioLogadoEmail"):
            flash("Você não pode remover seus próprios privilégios de admin!", "error")
            return redirect(url_for("usuarios.listar_usuarios"))
        self.__dao.definir_admin(email, 0)
        flash(f"Privilégios de admin removidos de {email}!", "success")
        return redirect(url_for("usuarios.listar_usuarios"))

    def excluir_usuario(self, email):
        if not session.get("tipo") == 1:
            return render_template("erro.html")
        if email == session.get("usuarioLogadoEmail"):
            flash("Você não pode excluir sua própria conta por aqui!", "error")
            return redirect(url_for("usuarios.listar_usuarios"))
        self.__dao.excluir_usuario(email)
        flash(f"Usuário {email} excluído com sucesso!", "success")
        return redirect(url_for("usuarios.listar_usuarios"))
