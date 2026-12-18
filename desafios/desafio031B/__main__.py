from desafios.desafio031B.retangulo import Retangulo


def main():
    r = Retangulo(5, 6)

    try:
        r.base = 4
        r.altura = -8

    except Exception as e:
        print(f"Ocorreu um erro do tipo {type(e).__name__}: {e}")

    print(r.medidas)

if __name__ == '__main__':
    main()