from rich import print
class Diario:
    def __init__(self, senha = 123):
        self.__segredos = []
        self.__senha = senha


    def escrever(self, msg):
        self.__segredos.append(msg)


    def ler(self, senha):
        if senha == self.__senha:
            print(f'[green b] ==== ACESSO LIBERADO ===')
            print('')
            for c in self.__segredos:
                print(f'- {c}')
            print('')
            print(f'[green b] === FIM DO DIÁRIO === [/]')
        else:
            raise ValueError('[ ERRO ] - SENHA INVÁLIDA')
