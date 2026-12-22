from hashlib import sha256

#Exercio que simula uma conta Bancária
class ContaBancaria:
    """
    Cria uma Conta Bancaria e permite fazer saques e depósitos
    """

    def __init__(self, id:int, nome:str = None, saldo:float = 0, chave:str = None):
        self._id = id # Protegido ( # )
        self._nome = nome # Protegido ( # )
        self.__saldo = saldo # Privado ( - )
        if chave is None:
            chave = self.pede_senha()

        self.__hash = sha256(chave.encode()).hexdigest()

        print(f'\033[32mConta {id} criado com sucesso\033[0m | Saldo atual: {self.__saldo:.2f}')
        print('=-' * 25)

    def pede_senha(self) -> str:
        from pwinput import pwinput
        while True:
            senha = str(pwinput('Senha: ')).strip()
            if len(senha) >= 6:
                break
        return senha

    def validar_senha(self, chave) -> bool:
        usuario = sha256(chave.encode()).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False

    def __str__(self):
        #return f'Conta -> {self.id} | Usuário -> {self.nome} | Saldo -> R${self.__saldo:.2f}'
        return f'Estado atual da conta: {self.__dict__}'


    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f'Deposito: R$ {self.__saldo:.2f} | ID do Usuário: {self._id}')
        print('\033[32mDepósito efetuado com Sucesso!\033[0m')
        print('=-' * 25)

    def sacar(self, valor:float, chave:str = None):
        valor = abs(valor)

        if chave is None:
            chave = self.pede_senha()

        if self.validar_senha(chave):
            if valor > self.__saldo:
                print(f'\033[31mSaque NEGADO!\033[0m - Saldo Insuficiente!')
            else:
                self.__saldo -= valor
                print(f'Saque de: {valor:.2f} | da conta con ID: {self._id} | Saldo atual: {self.__saldo:.2f}')
                print('\033[32mSaque efetuado com Sucesso!\033[0m')
                print('=-' * 25)
        else:
            print(f"\033[31mSenha não confere - SAQUE NÃO AUTORIZADO\033[0m")

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome:str = None):
        chave = self.pede_senha()

        if self.validar_senha(chave):
            if len(novo_nome) >= 5:
                self._nome = novo_nome
        else:
            print("\033[31mSenha não confere. Não foi possivel trocar o nome do Titular\031[0m")