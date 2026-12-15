from termostato import Termostato
from rich import print, inspect
from rich.panel import Panel

def main():
    t = Termostato()
    t.temperatura = 25

    inspect(t, methods=True, private=True)
    help(t)

    msg = Panel(f'A temperatura esta em {t.ftemperatura()}', title='Termostato', width=33)
    print(msg)


if __name__ == '__main__':
    main()