class Retangulo:
    def __init__(self, base, altura):
        self._base = base
        self._altura = altura

    @property
    def area(self):
        area = self._base * self._altura
        return area