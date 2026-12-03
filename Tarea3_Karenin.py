
def main():

    mapa_bme680 = {
        "0x60": {
            "status": True,
            "calib_val": 12,
            "limit": 100,
            "registro_adicional": {
                "status": False,
                "calib_val": 14
            }
        },

        "0x61": {
            "status": True,
            "calib_val": 55,
            "limit": 200
        },

        "0x62": {
            "status": False,
            "calib_val": 88,
            "limit": 90
        }
    }

    consultas = 0

    while consultas < 3:

        busqueda = input("Ingrese dirección o parámetro: ").strip()

        consultas += 1

        datos = mapa_bme680.get(busqueda)

        if datos is not None:

            print("Registro:", busqueda)

            for clave, valor in datos.items():
                print(clave, ":", valor)

        else:

            encontrado = False

            for direccion, registro in mapa_bme680.items():

                for clave, valor in registro.items():

                    if clave == busqueda:

                        print(direccion, "-", clave, ":", valor)

                        encontrado = True

                    if isinstance(valor, dict) and busqueda in valor:

                        print(
                            direccion,
                            "-",
                            busqueda,
                            ":",
                            valor.get(busqueda)
                        )

                        encontrado = True

            if not encontrado:
                print("Registro o parámetro no encontrado.")

    print("Fin de las consultas.")


if __name__ == "__main__":
    main()

