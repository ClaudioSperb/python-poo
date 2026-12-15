from rich import print

class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        self._area = base * altura


    @property
    def area(self):
        area = self._base * self._altura
        return area

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, valor):
        if valor < 1:
            raise ValueError('Valor da base incorreto')
        else:
            self._base = valor

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        if valor < 1:
            raise ValueError (f'Valor da Altura incorreta')
        else:
            self._altura = valor

    @property
    def medidas(self):
        return (f'Base -> {self._base}\n'
                f'Altura -> {self._altura}\n'
                f'Area = {self.area}')

