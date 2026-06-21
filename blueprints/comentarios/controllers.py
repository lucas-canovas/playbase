from flask import session, request, redirect, url_for, flash
from .dao import ComentarioDAO
from .models import Comentario

class ComentariosController:

    def __init__(self):
        self.__dao = ComentarioDAO()

    def adicionar(self, jogo_id):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado para comentar.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        texto = request.form.get("texto", "").strip()
        if not texto:
            flash("O comentário não pode estar vazio.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        email = session.get("usuarioLogadoEmail")
        comentario = Comentario(jogo_id=jogo_id, usuario_email=email, texto=texto)
        self.__dao.adicionar(comentario)

        flash("Comentário adicionado com sucesso!", "success")
        return redirect(url_for("jogos.listar_jogos"))

    def editar(self, comentario_id):
        if not session.get("usuarioLogado"):
            flash("Não autenticado.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        comentario = self.__dao.buscar_por_id(comentario_id)
        if not comentario:
            flash("Comentário não encontrado.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        is_admin = session.get("tipo") == 1
        if comentario.usuario_email != session.get("usuarioLogadoEmail") and not is_admin:
            flash("Sem permissão para editar este comentário.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        novo_texto = request.form.get("texto", "").strip()
        if not novo_texto:
            flash("O texto não pode estar vazio.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        self.__dao.atualizar(comentario_id, novo_texto)
        flash("Comentário atualizado com sucesso!", "success")
        return redirect(url_for("jogos.listar_jogos"))

    def excluir(self, comentario_id):
        if not session.get("usuarioLogado"):
            flash("Não autenticado.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        comentario = self.__dao.buscar_por_id(comentario_id)
        if not comentario:
            flash("Comentário não encontrado.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        is_admin = session.get("tipo") == 1
        if comentario.usuario_email != session.get("usuarioLogadoEmail") and not is_admin:
            flash("Sem permissão para excluir este comentário.", "error")
            return redirect(url_for("jogos.listar_jogos"))

        self.__dao.remover(comentario_id)
        flash("Comentário excluído com sucesso!", "success")
        return redirect(url_for("jogos.listar_jogos"))
