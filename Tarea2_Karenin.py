
import time


def protocolo_control_llenado():

    """Ejecuta la simulación del protocolo de control de llenado."""

    # Valores iniciales de la simulación.
    voltaje_alimentacion_base = 8.6
    rizado_tension_base = 1.0
    corriente_salida_base = 91.8

    # La simulación se realiza durante 25 iteraciones.
    for ciclo in range(1, 26):

        print("Protocolo de control de llenado")

        # Los valores aumentan 0.4 en cada ciclo.
        incremento = (ciclo - 1) * 0.4

        voltaje_alimentacion = (
            voltaje_alimentacion_base + incremento
        )

        rizado_tension = rizado_tension_base + incremento

        corriente_salida = corriente_salida_base + incremento

        print(
            f" Midiendo condiciones: "
            f"Voltaje={voltaje_alimentacion}V, "
            f"Rizado={rizado_tension}%, "
            f"Corriente={corriente_salida}mA"
        )

        # Verificación de las condiciones de alimentación.
        if not (9 <= voltaje_alimentacion <= 30):

            print(
                "Falla de alimentación: Voltaje fuera de rango. "
                "No se puede iniciar el sistema."
            )

            time.sleep(1)

        elif rizado_tension > 10:

            print(
                "Falla de alimentación: Rizado excedido. "
                "No se puede iniciar el sistema."
            )

            time.sleep(1)

        elif corriente_salida > 100:

            print(
                "Falla de alimentación: Corriente excedida. "
                "No se puede iniciar el sistema."
            )

            time.sleep(1)

        else:

            # El nivel aumenta 5 unidades en cada ciclo.
            nivel = (ciclo - 1) * 5

            print(
                f"Inicio del sistema: Empieza el trabajo "
                f"del sensor (Nivel actual: {nivel}%)"
            )

            # Evaluación del nivel y control de la bomba.
            if nivel == 0 or nivel == 100:
                print("Falla del sensor")

            elif 0 < nivel < 15:
                print("Bomba_on")

            elif 15 <= nivel <= 85:
                print("Operación normal")

            elif 85 < nivel < 100:
                print("Bomba_off")

            else:
                print("Reinicio de protocolo de llenado")

            time.sleep(1)


if __name__ == "__main__":
    protocolo_control_llenado()
