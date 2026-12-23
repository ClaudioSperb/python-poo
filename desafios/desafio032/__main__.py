from conta_bancaria import ContaBancaria

def main():

    cc = ContaBancaria(24, 'Cris', 1000, '123456')
    cc.sacar(500)
    cc.nome = 'Josiane'

    print(cc)
if __name__ == '__main__':
    main()