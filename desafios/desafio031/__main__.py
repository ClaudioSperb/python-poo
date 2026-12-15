from django.template.context_processors import media
from rich import print, inspect
from desafios.desafio031.retangulo import Retangulo


def main():
    a = Retangulo(3, 6)
    inspect(a, methods=True, private=True)


if __name__ == '__main__' :
    main()