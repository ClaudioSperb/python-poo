from diario_secreto import *
from rich import print, inspect

def main():
    d = Diario()
    d.escrever('Amo minha esposa Josiane')
    d.escrever('Amo minha filha Briana')
    d.escrever('Deus é bom o tempo todo')

    #inspect(d, methods=True, private=True)
    try:
        d.ler('1235')
    except Exception as e:
        print(f'[red b] [ ERRO ] - {e} [/]')

    #d.senha(14566)



if __name__ == '__main__':
    main()