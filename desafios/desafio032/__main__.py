from conta_bancaria import ContaBancaria

def main():
    cc = ContaBancaria(111, 'Claudio', 5000, 'Bri010223')
    cc.sacar(500)

    #cc.nome = 'Josiane'

if __name__ == '__main__':
    main()