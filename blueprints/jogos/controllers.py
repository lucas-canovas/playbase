from flask import render_template, request, redirect, url_for, flash, session
from .dao import JogoDAO
from .models import Jogo, JogoSinglePlayer, JogoMultiplayer
from blueprints.categorias.dao import CategoriaDAO
from blueprints.desenvolvedoras.dao import DesenvolvedoraDAO
import os
import time
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = os.path.join("static", "uploads", "jogos")

class JogosController:

    def __init__(self):
        self.__dao = JogoDAO()
        self.__categoria_dao = CategoriaDAO()
        self.__desenvolvedora_dao = DesenvolvedoraDAO()

    def listar_jogos(self):
        status_filter = False if session.get("tipo") == 1 else True
        jogos = self.__dao.carregar_jogos(status_filter=status_filter)
        from blueprints.comentarios.dao import ComentarioDAO
        comentarios_dao = ComentarioDAO()
        comentarios_por_jogo = {j.id: comentarios_dao.listar_por_jogo(j.id) for j in jogos}
        return render_template("jogos.html", jogos=jogos, comentarios_por_jogo=comentarios_por_jogo)

    def preparar_cadastro(self):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))
        categorias = self.__categoria_dao.listar_categorias()
        desenvolvedoras = self.__desenvolvedora_dao.listar()
        return render_template("cadastrar.html", categorias=categorias, desenvolvedoras=desenvolvedoras)

    def cadastrar_jogo(self):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))

        nome = request.form.get("nome")
        dataLancamento = request.form.get("dataLancamento")
        genero = request.form.get("genero")
        sinopse = request.form.get("sinopse")
        plataformas = request.form.get("plataformas")
        categoria_id = request.form.get("categoria_id")
        tipo = request.form.get("tipo")
        dev_ids = request.form.getlist("desenvolvedora_ids")
        arquivo = request.files.get("imagem")
        tag_lancamento = bool(request.form.get("tag_lancamento"))
        tag_destaque = bool(request.form.get("tag_destaque"))
        tag_promocao = bool(request.form.get("tag_promocao"))

        if not all([nome, dataLancamento, genero, sinopse, plataformas, categoria_id, tipo, dev_ids]):
            flash("Erro: Todos os campos são obrigatórios, incluindo o tipo do jogo!", "error")
            return self.preparar_cadastro()

        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        caminho_imagem = None
        if arquivo and arquivo.filename != "":
            nome_arquivo = str(time.time()) + "_" + secure_filename(arquivo.filename)
            caminho = os.path.join(UPLOAD_FOLDER, nome_arquivo)
            arquivo.save(caminho)
            caminho_imagem = caminho

            status = 'aprovado' if session.get("tipo") == 1 else 'pendente'

        if tipo == 'SinglePlayer':
            duracao_media = request.form.get("duracao_media")
            if not duracao_media:
                flash("Erro: Duração média é obrigatória para jogos Single Player!", "error")
                return self.preparar_cadastro()
            novo_jogo = JogoSinglePlayer(
                duracao_media=int(duracao_media),
                nome=nome, dataLancamento=dataLancamento, genero=genero, sinopse=sinopse,
                plataformas=plataformas, categoria_id=categoria_id, imagem=caminho_imagem,
                status=status, tag_lancamento=tag_lancamento, tag_destaque=tag_destaque, tag_promocao=tag_promocao
            )
        elif tipo == 'Multiplayer':
            max_jogadores = request.form.get("max_jogadores")
            modo_online = request.form.get("modo_online")
            if not max_jogadores or not modo_online:
                flash("Erro: Máximo de jogadores e Modo Online são obrigatórios para jogos Multiplayer!", "error")
                return self.preparar_cadastro()
            novo_jogo = JogoMultiplayer(
                max_jogadores=int(max_jogadores), modo_online=modo_online,
                nome=nome, dataLancamento=dataLancamento, genero=genero, sinopse=sinopse,
                plataformas=plataformas, categoria_id=categoria_id, imagem=caminho_imagem,
                status=status, tag_lancamento=tag_lancamento, tag_destaque=tag_destaque, tag_promocao=tag_promocao
            )
        else:
            flash("Tipo de jogo inválido!", "error")
            return self.preparar_cadastro()

        self.__dao.salvar_jogo(novo_jogo, dev_ids)
        flash(f"Sucesso: O jogo '{nome}' foi cadastrado!", "success")
        return redirect(url_for("jogos.listar_jogos"))

    def preparar_edicao(self, id):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))

        if session.get("tipo") != 1:
            return render_template("erro.html")

        jogo = self.__dao.buscar_jogo_por_id(id)
        if not jogo:
            flash("Erro: Jogo não encontrado!", "error")
            return redirect(url_for("jogos.listar_jogos"))

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
        categorias = self.__categoria_dao.listar_categorias()
        desenvolvedoras = self.__desenvolvedora_dao.listar()
        return render_template("editar.html", jogo=jogo, categorias=categorias, desenvolvedoras=desenvolvedoras)

    def editar_jogo(self, id):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))

        if session.get("tipo") != 1:
            return render_template("erro.html")

        jogo_atual = self.__dao.buscar_jogo_por_id(id)
        if not jogo_atual:
            flash("Erro: Jogo não encontrado!", "error")
            return redirect(url_for("jogos.listar_jogos"))

        nome = request.form.get("nome")
        dataLancamento = request.form.get("data")
        genero = request.form.get("genero")
        sinopse = request.form.get("sinopse")
        plataformas = request.form.get("plataformas")
        categoria_id = request.form.get("categoria_id")
        tipo = request.form.get("tipo")
        dev_ids = request.form.getlist("desenvolvedora_ids")
        arquivo = request.files.get("imagem")

        if session.get("tipo") == 1:
            tag_lancamento = bool(request.form.get("tag_lancamento"))
            tag_destaque = bool(request.form.get("tag_destaque"))
            tag_promocao = bool(request.form.get("tag_promocao"))
            status = request.form.get("status", jogo_atual.status)
        else:
            tag_lancamento = jogo_atual.tag_lancamento
            tag_destaque = jogo_atual.tag_destaque
            tag_promocao = jogo_atual.tag_promocao
            status = jogo_atual.status

        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        if arquivo and arquivo.filename != "":
            nome_arquivo = str(time.time()) + "_" + secure_filename(arquivo.filename)
            caminho = os.path.join(UPLOAD_FOLDER, nome_arquivo)
            arquivo.save(caminho)
            caminho_imagem = caminho
        else:
            caminho_imagem = jogo_atual.imagem

        if not all([nome, dataLancamento, genero, sinopse, plataformas, categoria_id, tipo, dev_ids]):
            flash("Erro: Todos os campos são obrigatórios!", "error")
            return redirect(url_for("jogos.editar_jogo", id=id))

        if tipo == 'SinglePlayer':
            duracao_media = request.form.get("duracao_media")
            if not duracao_media:
                flash("Erro: Duração média é obrigatória!", "error")
                return redirect(url_for("jogos.editar_jogo", id=id))
            jogo_atualizado = JogoSinglePlayer(
                duracao_media=int(duracao_media),
                nome=nome, dataLancamento=dataLancamento, genero=genero, sinopse=sinopse,
                plataformas=plataformas, categoria_id=categoria_id, id=id, imagem=caminho_imagem,
                status=status, tag_lancamento=tag_lancamento, tag_destaque=tag_destaque, tag_promocao=tag_promocao
            )
        elif tipo == 'Multiplayer':
            max_jogadores = request.form.get("max_jogadores")
            modo_online = request.form.get("modo_online")
            if not max_jogadores or not modo_online:
                flash("Erro: Máximo de jogadores e Modo Online são obrigatórios!", "error")
                return redirect(url_for("jogos.editar_jogo", id=id))
            jogo_atualizado = JogoMultiplayer(
                max_jogadores=int(max_jogadores), modo_online=modo_online,
                nome=nome, dataLancamento=dataLancamento, genero=genero, sinopse=sinopse,
                plataformas=plataformas, categoria_id=categoria_id, id=id, imagem=caminho_imagem,
                status=status, tag_lancamento=tag_lancamento, tag_destaque=tag_destaque, tag_promocao=tag_promocao
            )
        else:
            flash("Tipo de jogo inválido!", "error")
            return redirect(url_for("jogos.editar_jogo", id=id))

        self.__dao.atualizar_jogo(jogo_atualizado, dev_ids)
        flash(f"Sucesso: O jogo '{nome}' foi atualizado!", "success")
        return redirect(url_for("jogos.listar_jogos"))

    def remover_jogo(self, id):
        if not session.get("usuarioLogado"):
            flash("Você precisa estar logado!", "error")
            return redirect(url_for("usuarios.login"))

        if session.get("tipo") != 1:
            return render_template("erro.html")

        self.__dao.remover_jogo(id)
        flash("Sucesso: Jogo removido com sucesso!", "success")
        return redirect(url_for("jogos.listar_jogos"))

    def buscar_jogos(self):
        termo = request.args.get("busca")
        status_filter = False if session.get("tipo") == 1 else True
        if termo and termo.strip():
            jogos = self.__dao.buscar_jogos_por_nome(termo, status_filter=status_filter)
        else:
            jogos = self.__dao.carregar_jogos(status_filter=status_filter)
        from blueprints.comentarios.dao import ComentarioDAO
        comentarios_dao = ComentarioDAO()
        comentarios_por_jogo = {j.id: comentarios_dao.listar_por_jogo(j.id) for j in jogos}
        return render_template("jogos.html", jogos=jogos, termo=termo, comentarios_por_jogo=comentarios_por_jogo)

    def preparar_moderacao(self):
        if not session.get("tipo") == 1:
            return render_template("erro.html")

        todos_jogos = self.__dao.carregar_jogos(status_filter=False)
        pendentes = [j for j in todos_jogos if j.status != 'aprovado']
        return render_template("moderacao_jogos.html", jogos=pendentes)

    def moderar_jogo(self, id, status):
        if not session.get("tipo") == 1:
            return render_template("erro.html")

        if status == 'aprovado':
            self.__dao.atualizar_status(id, 'aprovado')
            flash("Jogo aprovado com sucesso!", "success")
        elif status == 'rejeitado':
            self.__dao.remover_jogo(id)
            flash("Jogo rejeitado e removido do sistema!", "success")
        else:
            flash("Status inválido!", "error")
            return redirect(url_for("jogos.moderacao"))

        return redirect(url_for("jogos.moderacao"))
