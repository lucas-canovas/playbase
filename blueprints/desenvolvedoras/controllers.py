from flask import render_template, request, redirect, url_for, flash, session
from .dao import DesenvolvedoraDAO
from .models import Desenvolvedora


class DesenvolvedoraController:

    def __init__(self):
        self.__dao = DesenvolvedoraDAO()

    def listar_desenvolvedoras(self):
        desenvolvedoras = self.__dao.listar()
        return render_template("desenvolvedoras/desenvolvedoras.html", desenvolvedoras=desenvolvedoras)

    def cadastrar_desenvolvedora(self):
        if session.get("tipo") != 1:
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))

        nome = request.form.get("nome")
        if not nome:
            flash("Erro: O nome da desenvolvedora é obrigatório!", "error")
            return redirect(url_for("desenvolvedoras.listar_desenvolvedoras"))

        nova = Desenvolvedora(nome)
        self.__dao.inserir(nova)
        flash(f"Desenvolvedora '{nome}' cadastrada com sucesso!", "success")
        return redirect(url_for("desenvolvedoras.listar_desenvolvedoras"))

    def editar_desenvolvedora(self, id):
        if session.get("tipo") != 1:
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))

        nome = request.form.get("nome")
        if not nome:
            flash("Erro: O nome da desenvolvedora é obrigatório!", "error")
            return redirect(url_for("desenvolvedoras.listar_desenvolvedoras"))

        desenvolvedora = Desenvolvedora(nome, desenvolvedora_id=id)
        self.__dao.atualizar(desenvolvedora)
        flash(f"Desenvolvedora '{nome}' atualizada com sucesso!", "success")
        return redirect(url_for("desenvolvedoras.listar_desenvolvedoras"))

    def remover_desenvolvedora(self, id):
        if session.get("tipo") != 1:
            flash("Página apenas para administradores!", "error")
            return redirect(url_for("jogos.listar_jogos"))

        self.__dao.remover(id)
        flash("Desenvolvedora removida com sucesso!", "success")
        return redirect(url_for("desenvolvedoras.listar_desenvolvedoras"))
