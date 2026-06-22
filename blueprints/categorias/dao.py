from .models import Categoria
from blueprints.base.dao import BaseDAO


class CategoriaDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def listar_categorias(self):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id, nome FROM categorias")
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    def adicionar_categoria(self, nome):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("INSERT INTO categorias(nome) VALUES (%s)", (nome,))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def remover_categoria(self, id):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("DELETE FROM categorias WHERE id=%s", (id,))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def atualizar_categoria(self, id, nome):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("UPDATE categorias SET nome=%s WHERE id=%s", (nome, id))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()
