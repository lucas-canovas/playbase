from .models import Usuario
from blueprints.base.dao import BaseDAO
from werkzeug.security import check_password_hash


class UsuarioDAO(BaseDAO):

    def __init__(self):
        super().__init__()

    def adicionar_usuario(self, usuario):
        if self.verificar_cadastrado(usuario.email):
            return "email"
        sql = "INSERT INTO usuarios(nome, email, senha, foto, is_admin) VALUES (%s, %s, %s, %s, %s)"
        valores = (usuario.nome, usuario.email, usuario.senha, usuario.foto, usuario.pode_moderar())
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute(sql, valores)
            conexao.commit()
            return True
        finally:
            cursor.close()
            conexao.close()

    def verificar_cadastrado(self, email):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM usuarios WHERE email=%s", (email,))
            return cursor.fetchone() is not None
        finally:
            cursor.close()
            conexao.close()

    def verificar_login(self, usuario):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM usuarios WHERE email=%s", (usuario.email,))
            linha = cursor.fetchone()
            if not linha:
                return None
            if not check_password_hash(linha["senha"], usuario.senha):
                return "senhaErrada"
            return "senhaCorreta"
        finally:
            cursor.close()
            conexao.close()

    def buscar_usuario(self, email):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM usuarios WHERE email=%s", (email,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conexao.close()

    def listar_usuarios(self):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT email, nome, foto, is_admin FROM usuarios ORDER BY nome")
            return cursor.fetchall()
        finally:
            cursor.close()
            conexao.close()

    def definir_admin(self, email, valor):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("UPDATE usuarios SET is_admin=%s WHERE email=%s", (valor, email))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def excluir_usuario(self, email):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("DELETE FROM usuarios WHERE email=%s", (email,))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def atualizar_usuario(self, nome, senha, foto, email):
        sql = "UPDATE usuarios SET nome=%s, senha=%s, foto=%s WHERE email=%s"
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute(sql, (nome, senha, foto, email))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def salvar_token_reset(self, email, token):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute("UPDATE usuarios SET reset_token=%s WHERE email=%s", (token, email))
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

    def buscar_usuario_por_token(self, token):
        conexao = self._get_connection()
        cursor = conexao.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM usuarios WHERE reset_token=%s", (token,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conexao.close()

    def atualizar_senha(self, email, nova_senha_hash):
        conexao = self._get_connection()
        cursor = conexao.cursor()
        try:
            cursor.execute(
                "UPDATE usuarios SET senha=%s, reset_token=NULL WHERE email=%s",
                (nova_senha_hash, email)
            )
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()
