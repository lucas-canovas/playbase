from flask import render_template, request, redirect, url_for, flash, session
from .dao import CategoriaDAO


class CategoriasController:

    def __init__(self):
        self.__dao = CategoriaDAO()

    def listar_categorias(self):
        if not session.get("tipo"):
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))
        categorias = self.__dao.listar_categorias()
        return render_template("categorias.html", categorias=categorias)

    def adicionar_categoria(self):
        if not session.get("tipo"):
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))
        nome = request.form.get("nome")
        if not nome:
            flash("Nome não pode ser vazio!", "error")
            return redirect(url_for("categorias.listar_categorias"))
        self.__dao.adicionar_categoria(nome)
        flash("Categoria adicionada!", "success")
        return redirect(url_for("categorias.listar_categorias"))

    def remover_categoria(self, id):
        if not session.get("tipo"):
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))
        self.__dao.remover_categoria(id)
        flash("Categoria removida!", "success")
        return redirect(url_for("categorias.listar_categorias"))

    def editar_categoria(self, id):
        if not session.get("tipo"):
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))
        nome = request.form.get("nome")
        if not nome:
            flash("Nome inválido!", "error")
            return redirect(url_for("categorias.listar_categorias"))
        self.__dao.atualizar_categoria(id, nome)
        flash("Categoria atualizada!", "success")
        return redirect(url_for("categorias.listar_categorias"))
