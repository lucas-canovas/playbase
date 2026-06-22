from .models import Desenvolvedora
from blueprints.base.dao import BaseDAO


class DesenvolvedoraDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def listar(self):
        sql = "SELECT id, nome FROM desenvolvedoras"
        lista = []

        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute(sql)
            for linha in cursor.fetchall():
                desenvolvedora = Desenvolvedora(linha["nome"], desenvolvedora_id=linha["id"])
                lista.append(desenvolvedora)
        finally:
            cursor.close()
            conexao.close()

        return lista

    def buscar_por_id(self, id_desenvolvedora):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)

        try:
            cursor.execute("SELECT id, nome FROM desenvolvedoras WHERE id=%s", (id_desenvolvedora,))
            linha = cursor.fetchone()
            if linha:
                return Desenvolvedora(linha["nome"], desenvolvedora_id=linha["id"])
            return None
        finally:
            cursor.close()
            conexao.close()

    def inserir(self, desenvolvedora):
        conexao = self._get_connection()
        cursor = conexao.cursor()

        try:
            cursor.execute("INSERT INTO desenvolvedoras(nome) VALUES (%s)", (desenvolvedora.nome,))
            conexao.commit()
            desenvolvedora.id = cursor.lastrowid
        finally:
            cursor.close()
            conexao.close()

        return desenvolvedora.id

    def atualizar(self, desenvolvedora):
        conexao = self._get_connection()
        cursor = conexao.cursor()

        try:
            cursor.execute("UPDATE desenvolvedoras SET nome=%s WHERE id=%s", (desenvolvedora.nome, desenvolvedora.id))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def remover(self, id_desenvolvedora):
        conexao = self._get_connection()
        cursor = conexao.cursor()

        try:
            cursor.execute("DELETE FROM desenvolvedoras WHERE id=%s", (id_desenvolvedora,))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()
