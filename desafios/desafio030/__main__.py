from desafios.desafio030.credencial import Credencial
from rich import print,inspect


def main():
    c = Credencial('claudio')
    inspect(c, private=True, methods=True)

    c.validar_senha('claudio')


if __name__ == '__main__':
    main()