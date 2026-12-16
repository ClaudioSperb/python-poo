from rich import print
class Diario:
    def __init__(self, senha = '123'):
        self.__segredos = []
        self.__senha = senha


    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg.strip())


    def ler(self, senha = None):
        if senha != self.__senha:
            raise PermissionError('[ ERRO ] - SENHA INVÁLIDA')
        else:
            print(f'[green b] ==== ACESSO LIBERADO ===')
            print('')
            for c in self.__segredos:
                print(f'- {c}')
            print('')
            print(f'[green b] === FIM DO DIÁRIO === [/]')

    @property
    def senha(self):
        raise PermissionError('Você não tem permissão para ver a senha')