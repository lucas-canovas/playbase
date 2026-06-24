from .models import Jogo, JogoSinglePlayer, JogoMultiplayer
from blueprints.base.dao import BaseDAO
from blueprints.desenvolvedoras.models import Desenvolvedora

class JogoDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def _instantiate_jogo(self, linha):
        tipo = linha["tipo"]
        kwargs = {
            "nome": linha["nome"],
            "dataLancamento": linha["dataLancamento"],
            "genero": linha["genero"],
            "sinopse": linha["sinopse"],
            "plataformas": linha["plataformas"],
            "id": linha["id"],
            "imagem": linha["imagem"],
            "categoria_id": linha["categoria_id"],
            "categoria_nome": linha.get("categoria_nome"),
            "tag_lancamento": linha["tag_lancamento"],
            "tag_destaque": linha["tag_destaque"],
            "tag_promocao": linha["tag_promocao"],
            "status": linha["status"],
        }

        if tipo == 'SinglePlayer':
            return JogoSinglePlayer(duracao_media=linha["duracao_media"], **kwargs)
        elif tipo == 'Multiplayer':
            return JogoMultiplayer(max_jogadores=linha["max_jogadores"], modo_online=linha["modo_online"], **kwargs)
        else:
                                                                       return None

    def carregar_jogos(self, status_filter=None):
        sql = """
            SELECT j.id, j.nome, j.dataLancamento, j.genero, j.sinopse,
                   j.plataformas, j.imagem, j.categoria_id, j.status, j.tipo,
                   j.duracao_media, j.max_jogadores, j.modo_online,
                   j.tag_lancamento, j.tag_destaque, j.tag_promocao,
                   c.nome AS categoria_nome,
                   d.id AS dev_id, d.nome AS dev_nome
            FROM jogos j
            JOIN categorias c ON j.categoria_id = c.id
            LEFT JOIN jogos_desenvolvedoras jd ON j.id = jd.jogo_id
            LEFT JOIN desenvolvedoras d ON jd.desenvolvedora_id = d.id
        """
        if status_filter:
            sql += " WHERE j.status = 'aprovado'"

        sql += " ORDER BY j.id"

        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        jogos_map = {}
        try:
            cursor.execute(sql)
            for linha in cursor.fetchall():
                jid = linha["id"]
                if jid not in jogos_map:
                    jogo = self._instantiate_jogo(linha)
                    if jogo:
                        jogos_map[jid] = jogo
                if linha["dev_id"]:
                    jogos_map[jid].adicionar_desenvolvedora(
                        Desenvolvedora(linha["dev_nome"], linha["dev_id"])
                    )
        finally:
            cursor.close()
            conexao.close()
        return list(jogos_map.values())

    def __salvar_desenvolvedoras(self, cursor, jogo_id, dev_ids):
        for did in dev_ids:
            cursor.execute(
                "INSERT INTO jogos_desenvolvedoras(jogo_id, desenvolvedora_id) VALUES (%s, %s)",
                (jogo_id, did)
            )

    def salvar_jogo(self, jogo, dev_ids):
        sql = """INSERT INTO jogos
                 (nome, dataLancamento, genero, sinopse, plataformas, imagem,
                  categoria_id, tag_lancamento, tag_destaque, tag_promocao, status, tipo,
                  duracao_media, max_jogadores, modo_online)
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

        valores = (
            jogo.nome, jogo.dataLancamento, jogo.genero,
            jogo.sinopse, jogo.plataformas, jogo.imagem, jogo.categoria_id,
            jogo.tag_lancamento, jogo.tag_destaque, jogo.tag_promocao,
            jogo.status, jogo.tipo(),
        )

        if isinstance(jogo, JogoSinglePlayer):
            valores += (jogo.duracao_media, None, None)
        elif isinstance(jogo, JogoMultiplayer):
            valores += (None, jogo.max_jogadores, jogo.modo_online)
        else:
            valores += (None, None, None)

        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute(sql, valores)
            jogo.id = cursor.lastrowid
            self.__salvar_desenvolvedoras(cursor, jogo.id, dev_ids)
            conexao.commit()
            return jogo.id
        finally:
            cursor.close()
            conexao.close()

    def buscar_jogo_por_id(self, id_jogo):
        sql = """
            SELECT j.id, j.nome, j.dataLancamento, j.genero, j.sinopse,
                   j.plataformas, j.imagem, j.categoria_id, j.status, j.tipo,
                   j.duracao_media, j.max_jogadores, j.modo_online,
                   j.tag_lancamento, j.tag_destaque, j.tag_promocao,
                   d.id AS dev_id, d.nome AS dev_nome
            FROM jogos j
            LEFT JOIN jogos_desenvolvedoras jd ON j.id = jd.jogo_id
            LEFT JOIN desenvolvedoras d ON jd.desenvolvedora_id = d.id
            WHERE j.id = %s
        """
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        jogo = None
        try:
            cursor.execute(sql, (id_jogo,))
            for linha in cursor.fetchall():
                if jogo is None:
                    jogo = self._instantiate_jogo(linha)
                if jogo and linha["dev_id"]:
                    jogo.adicionar_desenvolvedora(
                        Desenvolvedora(linha["dev_nome"], linha["dev_id"])
                    )
        finally:
            cursor.close()
            conexao.close()
        return jogo

    def atualizar_jogo(self, jogo, dev_ids):
        sql = """UPDATE jogos
                 SET nome=%s, dataLancamento=%s, genero=%s, sinopse=%s,
                     plataformas=%s, imagem=%s, categoria_id=%s,
                     tag_lancamento=%s, tag_destaque=%s, tag_promocao=%s,
                     status=%s, tipo=%s, duracao_media=%s, max_jogadores=%s, modo_online=%s
                 WHERE id=%s"""

        valores = (
            jogo.nome, jogo.dataLancamento, jogo.genero,
            jogo.sinopse, jogo.plataformas, jogo.imagem, jogo.categoria_id,
            jogo.tag_lancamento, jogo.tag_destaque, jogo.tag_promocao,
            jogo.status, jogo.tipo(),
        )

        if isinstance(jogo, JogoSinglePlayer):
            valores += (jogo.duracao_media, None, None)
        elif isinstance(jogo, JogoMultiplayer):
            valores += (None, jogo.max_jogadores, jogo.modo_online)
        else:
            valores += (None, None, None)

        valores += (jogo.id,)

        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute(sql, valores)
            cursor.execute("DELETE FROM jogos_desenvolvedoras WHERE jogo_id=%s", (jogo.id,))
            self.__salvar_desenvolvedoras(cursor, jogo.id, dev_ids)
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def remover_jogo(self, id_jogo):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("DELETE FROM jogos_desenvolvedoras WHERE jogo_id=%s", (id_jogo,))
            cursor.execute("DELETE FROM jogos WHERE id=%s", (id_jogo,))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def buscar_jogos_por_nome(self, termo, status_filter=None):
        sql = """
            SELECT j.id, j.nome, j.dataLancamento, j.genero, j.sinopse,
                   j.plataformas, j.imagem, j.categoria_id, j.status, j.tipo,
                   j.duracao_media, j.max_jogadores, j.modo_online,
                   c.nome AS categoria_nome,
                   j.tag_lancamento, j.tag_destaque, j.tag_promocao,
                   d.id AS dev_id, d.nome AS dev_nome
            FROM jogos j
            JOIN categorias c ON j.categoria_id = c.id
            LEFT JOIN jogos_desenvolvedoras jd ON j.id = jd.jogo_id
            LEFT JOIN desenvolvedoras d ON jd.desenvolvedora_id = d.id
            WHERE j.nome LIKE %s
        """
        if status_filter:
            sql += " AND j.status = 'aprovado'"

        sql += " ORDER BY j.id"

        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        jogos_map = {}
        try:
            cursor.execute(sql, (f"%{termo}%",))
            for linha in cursor.fetchall():
                jid = linha["id"]
                if jid not in jogos_map:
                    jogo = self._instantiate_jogo(linha)
                    if jogo:
                        jogos_map[jid] = jogo
                if linha["dev_id"]:
                    jogos_map[jid].adicionar_desenvolvedora(
                        Desenvolvedora(linha["dev_nome"], linha["dev_id"])
                    )
        finally:
            cursor.close()
            conexao.close()
        return list(jogos_map.values())

    def atualizar_status(self, id_jogo, novo_status):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("UPDATE jogos SET status=%s WHERE id=%s", (novo_status, id_jogo))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()
