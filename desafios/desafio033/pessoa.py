from datetime import datetime
from abc import ABC, abstractmethod

data_atual = datetime.now().year
print(data_atual)

class Pessoa(ABC):
    def __init__(self, nome, nascimento):
        self._nome = nome
        self._nascimento = None

    @property
    def nascimento(self):
        pass

    @nascimento.setter
    def nascimento(self, ano):
        pass

    @property
    def idade(self):
        pass

    @idade.setter
    def idade(self, valor):
        raise PermissionError("Você não pode alterar a idade. Mude o ano de Nascimento!")

class Aluno(Pessoa):

    cursos_oficiais = ['ADM', 'ADS', 'ENG', 'CONT']

    def __int__(self, nome:str, nascimento:int):
        super().__init__(nome, nascimento)
        self._curso = None

    @property
    def curso(self):
        pass

    @curso.setter
    def curso(self, curso):
        pass

    def add_curso(self):
        pass
