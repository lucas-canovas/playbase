class Desenvolvedora:

    def __init__(self, nome_desenvolvedora, desenvolvedora_id=None):
        self.__nome = nome_desenvolvedora
        self.__id = desenvolvedora_id

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        self.__nome = valor

    def to_dict(self):
        return {
            'id': self.__id,
            'nome': self.__nome
        }

    def __eq__(self, other):
        if isinstance(other, Desenvolvedora):
            return self.id == other.id
        return False
