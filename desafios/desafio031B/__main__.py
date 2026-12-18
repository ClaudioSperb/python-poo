from desafios.desafio031B.retangulo import Retangulo

def main():
    r = Retangulo()

    try:
        r.medidas = (5 , 5)
        r.base = 7

    except Exception as e:
        print(f"Ocorreu um erro do tipo {type(e).__name__}: {e}")

    print(r.medidas)

if __name__ == '__main__':
    main()