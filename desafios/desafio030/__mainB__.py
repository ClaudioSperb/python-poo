from desafios.desafio030.credencialB import Credencial
from rich import print, inspect

def main():
    c = Credencial()
    c.senha = input('Digite sua senha: ')

    #print(c.senha)

    c.validar('Bri123')
    #inspect(c, private=True)

if __name__ == '__main__':
    main()