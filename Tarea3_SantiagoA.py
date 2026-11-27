registro_mpu = { 
"0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "sampling_rate": 1000}, 
"0x3C": {"register_name": "ACCEL_YOUT_H"},
"0x3D": {"register_name": "ACCEL_YOUT_L", "bit_mask": 0xE0,"sampling_rate": 1000}, 
"0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": [0x00, 0x40],"sampling_rate": 100}  
} 
# Ciclo para establecer un rango de máximo 6 busquedas
for i in range(6):

    # Solicitud al usuario de ingresar un registro a consultar
    direccion = input(" \nIngrese una dirección hexadecimal:")

    # Uso del metodo.get()
    registro = registro_mpu.get(direccion)

    # Condicional para implimentar con el resultado del metodo.get()
    if registro is not None:
        print("Especificaciones del registro:\n")

        # Iteración por el diccionario 
        for clave, valor in registro.items():
            print(f"{clave}: {valor}")

    else:
        print("La dirección ingresada no existe.")
