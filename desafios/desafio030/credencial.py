import hashlib

class Credencial:
    def __init__(self, senha):
        self.__senha = senha

    @property
    def senha(self):
        self.__senha = hashlib.sha256(self.__senha.encode("utf-8")).hexdigest()
        return self.__senha

