from desafios.desafio030.credencial import Credencial
from rich import print,inspect


def main():
    c = Credencial('Claudio')
    inspect(c, private=True, methods=True)


if __name__ == '__main__':
    main()