from abc import ABC, abstractmethod

class Usuario(ABC):
    def __init__(self, nome, email, senha, foto="default.png"):
        self._nome = nome
        self._email = email
        self._senha = senha
        self._foto = foto

    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def pode_moderar(self):
        pass

    @property
    def foto(self):
        return self._foto

    @foto.setter
    def foto(self, valor):
        self._foto = valor

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        self._nome = valor

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        self._email = valor

    @property
    def senha(self):
        return self._senha

    @senha.setter
    def senha(self, valor):
        self._senha = valor

    def to_dict(self):
        return {
            'nome': self._nome,
            'email': self._email,
            'foto': self._foto,
            'tipo': self.tipo(),
        }

class UsuarioComum(Usuario):
    def tipo(self):
        return "Usuário Comum"

    def pode_moderar(self):
        return False

class UsuarioAdministrador(Usuario):
    def tipo(self):
        return "Administrador"

    def pode_moderar(self):
        return True
