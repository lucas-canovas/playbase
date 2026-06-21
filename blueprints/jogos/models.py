from abc import ABC, abstractmethod

class Jogo(ABC):
    def __init__(self, nome, dataLancamento, genero, sinopse, plataformas,
                 categoria_id=None, id=None, imagem=None, status='pendente',
                 tag_lancamento=False, tag_destaque=False, tag_promocao=False,
                 categoria_nome=None, desenvolvedoras=None):
        self._nome = nome
        self._dataLancamento = dataLancamento
        self._genero = genero
        self._sinopse = sinopse
        self._plataformas = plataformas
        self._id = id
        self._imagem = imagem
        self._categoria_id = categoria_id
        self._status = status
        self._tag_lancamento = bool(tag_lancamento)
        self._tag_destaque = bool(tag_destaque)
        self._tag_promocao = bool(tag_promocao)
        self._categoria_nome = categoria_nome
        self._desenvolvedoras = desenvolvedoras if desenvolvedoras is not None else []

    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    def adicionar_desenvolvedora(self, desenvolvedora):
        self._desenvolvedoras.append(desenvolvedora)

    def nome_desenvolvedoras(self):
        return ", ".join(d.nome for d in self._desenvolvedoras)

    @property
    def desenvolvedoras(self):
        return self._desenvolvedoras

    @desenvolvedoras.setter
    def desenvolvedoras(self, valor):
        self._desenvolvedoras = valor

    @property
    def categoria_nome(self):
        return self._categoria_nome

    @categoria_nome.setter
    def categoria_nome(self, valor):
        self._categoria_nome = valor

    @property
    def tag_lancamento(self):
        return self._tag_lancamento

    @tag_lancamento.setter
    def tag_lancamento(self, valor):
        self._tag_lancamento = bool(valor)

    @property
    def tag_destaque(self):
        return self._tag_destaque

    @tag_destaque.setter
    def tag_destaque(self, valor):
        self._tag_destaque = bool(valor)

    @property
    def tag_promocao(self):
        return self._tag_promocao

    @tag_promocao.setter
    def tag_promocao(self, valor):
        self._tag_promocao = bool(valor)

    @property
    def categoria_id(self):
        return self._categoria_id

    @categoria_id.setter
    def categoria_id(self, valor):
        self._categoria_id = valor

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        self._nome = valor

    @property
    def dataLancamento(self):
        return self._dataLancamento

    @dataLancamento.setter
    def dataLancamento(self, valor):
        self._dataLancamento = valor

    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, valor):
        self._genero = valor

    @property
    def sinopse(self):
        return self._sinopse

    @sinopse.setter
    def sinopse(self, valor):
        self._sinopse = valor

    @property
    def plataformas(self):
        return self._plataformas

    @plataformas.setter
    def plataformas(self, valor):
        self._plataformas = valor

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, valor):
        self._id = valor

    @property
    def imagem(self):
        return self._imagem

    @imagem.setter
    def imagem(self, valor):
        self._imagem = valor

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, valor):
        self._status = valor

    def _common_dict(self):
        return {
            'id': self._id,
            'nome': self._nome,
            'dataLancamento': self._dataLancamento,
            'genero': self._genero,
            'sinopse': self._sinopse,
            'plataformas': self._plataformas,
            'imagem': self._imagem,
            'categoria_id': self._categoria_id,
            'categoria_nome': self._categoria_nome,
            'tag_lancamento': self._tag_lancamento,
            'tag_destaque': self._tag_destaque,
            'tag_promocao': self._tag_promocao,
            'status': self._status,
            'tipo': self.tipo(),
            'desenvolvedoras': [d.to_dict() if hasattr(d, 'to_dict') else d for d in self._desenvolvedoras],
        }

class JogoSinglePlayer(Jogo):
    def __init__(self, duracao_media, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._duracao_media = duracao_media

    def tipo(self):
        return "SinglePlayer"

    @property
    def duracao_media(self):
        return self._duracao_media

    @duracao_media.setter
    def duracao_media(self, valor):
        self._duracao_media = valor

    def to_dict(self):
        d = self._common_dict()
        d['duracao_media'] = self._duracao_media
        return d

class JogoMultiplayer(Jogo):
    def __init__(self, max_jogadores, modo_online, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._max_jogadores = max_jogadores
        self._modo_online = modo_online

    def tipo(self):
        return "Multiplayer"

    @property
    def max_jogadores(self):
        return self._max_jogadores

    @max_jogadores.setter
    def max_jogadores(self, valor):
        self._max_jogadores = valor

    @property
    def modo_online(self):
        return self._modo_online

    @modo_online.setter
    def modo_online(self, valor):
        self._modo_online = valor

    def to_dict(self):
        d = self._common_dict()
        d['max_jogadores'] = self._max_jogadores
        d['modo_online'] = self._modo_online
        return d
