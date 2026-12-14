import hashlib

class Credencial:
    def __init__(self, senha):
        senha = hashlib.sha256(senha.encode("utf-8")).hexdigest()
        self.__senha = senha

    def validar_senha(self, chave):
        pass

    @property
    def senha(self):
        return self.__senha