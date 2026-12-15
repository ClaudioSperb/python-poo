from desafios.desafio030.credencial import Credencial
from rich import print,inspect


def main():
    c = Credencial('Bri')
    inspect(c, private=True, methods=True)

    c.validar_senha('Bri')


if __name__ == '__main__':
    main()