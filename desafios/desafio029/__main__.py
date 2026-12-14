from diario_secreto import *
from rich import print, inspect

def main():
    d = Diario()
    d.escrever('Amo minha esposa Josiane')
    d.escrever('Amo minha filha Briana')
    d.escrever('Deus é bom o tempo todo')

    d.ler(5465684)

    #inspect(d, methods=True, private=True)


if __name__ == '__main__':
    main()