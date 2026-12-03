
import Tarea2_SantiagoAin
import Tarea3_SantiagoAin
import Tarea2_Karenin
import Tarea3_Karenin


def main():

    print("\n========================================")
    print(" INICIO DE EJECUCIÓN DE LAS CUATRO TAREAS")
    print("========================================\n")

    print("\n>>> TAREA 2 - SANTIAGO: REGISTROS MPU\n")
    Tarea2_SantiagoAin.main()

    print("\n>>> TAREA 3 - SANTIAGO: AUTOCLAVE\n")
    Tarea3_SantiagoAin.main()

    print("\n>>> TAREA 2 - KAREN: CONTROL DE LLENADO\n")
    Tarea2_Karenin.protocolo_control_llenado()

    print("\n>>> TAREA 3 - KAREN: REGISTROS BME680\n")
    Tarea3_Karenin.main()

    print("\n========================================")
    print(" FINALIZACIÓN DE LAS CUATRO TAREAS")
    print("========================================")


if __name__ == "__main__":
    main()
