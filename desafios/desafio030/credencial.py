import hashlib
from rich import print

class Credencial:
    def __init__(self, senha):
        senha = hashlib.sha256(senha.encode("utf-8")).hexdigest()
        self.__senha = senha

    def validar_senha(self, chave):
        chave = hashlib.sha256(chave.encode("utf-8")).hexdigest()
        if chave == self.senha:
            print(True)
            print(f'[green b]SENHA VALIDADA[/]')
        else:
            print(False)
            print('[red b]SENHA INCORRETA[/]')

    @property
    def senha(self):
        return self.__senha