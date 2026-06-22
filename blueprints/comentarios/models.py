class Comentario:
    def __init__(self, jogo_id, usuario_email, texto, id=None,
                 usuario_nome=None, usuario_foto=None, criado_em=None):
        self.__id = id
        self.__jogo_id = jogo_id
        self.__usuario_email = usuario_email
        self.__texto = texto
        self.__usuario_nome = usuario_nome
        self.__usuario_foto = usuario_foto
        self.__criado_em = criado_em

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def jogo_id(self):
        return self.__jogo_id

    @property
    def usuario_email(self):
        return self.__usuario_email

    @property
    def texto(self):
        return self.__texto

    @texto.setter
    def texto(self, valor):
        self.__texto = valor

    @property
    def usuario_nome(self):
        return self.__usuario_nome

    @property
    def usuario_foto(self):
        return self.__usuario_foto

    @property
    def criado_em(self):
        return self.__criado_em

    def to_dict(self):
        return {
            'id': self.__id,
            'jogo_id': self.__jogo_id,
            'usuario_email': self.__usuario_email,
            'usuario_nome': self.__usuario_nome,
            'usuario_foto': self.__usuario_foto,
            'texto': self.__texto,
            'criado_em': str(self.__criado_em) if self.__criado_em else None,
        }
