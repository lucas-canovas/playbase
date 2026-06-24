from .models import Comentario
from blueprints.base.dao import BaseDAO

class ComentarioDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def listar_por_jogo(self, jogo_id):
        sql = """
            SELECT c.id, c.jogo_id, c.usuario_email, c.texto, c.criado_em,
                   u.nome AS usuario_nome, u.foto AS usuario_foto
            FROM comentarios c
            JOIN usuarios u ON c.usuario_email = u.email
            WHERE c.jogo_id = %s
            ORDER BY c.criado_em DESC
        """
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute(sql, (jogo_id,))
            linhas = cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()
        return [
            Comentario(
                jogo_id=l["jogo_id"],
                usuario_email=l["usuario_email"],
                texto=l["texto"],
                id=l["id"],
                usuario_nome=l["usuario_nome"],
                usuario_foto=l["usuario_foto"],
                criado_em=l["criado_em"],
            )
            for l in linhas
        ]

    def adicionar(self, comentario):
        sql = "INSERT INTO comentarios (jogo_id, usuario_email, texto) VALUES (%s, %s, %s)"
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute(sql, (comentario.jogo_id, comentario.usuario_email, comentario.texto))
            conexao.commit()
            comentario.id = cursor.lastrowid
            return comentario
        finally:
            cursor.close()
            conexao.close()

    def buscar_por_id(self, comentario_id):
        sql = "SELECT * FROM comentarios WHERE id = %s"
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute(sql, (comentario_id,))
            l = cursor.fetchone()
        finally:
            cursor.close()
            conexao.close()
        if not l:
            return None
        return Comentario(
            jogo_id=l["jogo_id"],
            usuario_email=l["usuario_email"],
            texto=l["texto"],
            id=l["id"],
            criado_em=l["criado_em"],
        )

    def atualizar(self, comentario_id, novo_texto):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("UPDATE comentarios SET texto=%s WHERE id=%s", (novo_texto, comentario_id))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def remover(self, comentario_id):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("DELETE FROM comentarios WHERE id=%s", (comentario_id,))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()
