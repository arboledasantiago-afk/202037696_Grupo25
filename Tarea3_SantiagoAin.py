
def main():
    sistema_activo = True

    while sistema_activo:
        temperatura = float(input("Ingrese el valor de la temperatura: "))

        if temperatura < 115:
            while temperatura < 115:
                temperatura += 2
                print(f" T = {temperatura}°C  Estado: Calentando autoclave")

        elif temperatura >= 115 and temperatura <= 121:
            while temperatura >= 115 and temperatura <= 121:
                temperatura += 1
                print(f" T = {temperatura}°C  Estado: Fase estable de esterilización")

        elif temperatura > 130:
            print(f" T = {temperatura}°C  ALERTA CRÍTICA: Parada de emergencia ")
            sistema_activo = False

        else:
            while temperatura > 121 and temperatura <= 130:
                temperatura -= 3
                print(f" T = {temperatura}°C  Estado: Enfriamiento activo ")

if __name__ == "__main__":
    main()
