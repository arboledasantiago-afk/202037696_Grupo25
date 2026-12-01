import time

def protocolo_control_llenado():
    # Valores al inicio de la simulación determinados al azar.
    voltaje_alimentacion_base = 8.6
    rizado_tension_base = 1.0
    corriente_salida_base = 91.8

    # Para efectos de la simulación, esta se hará en un ciclo de 25 iteraciones
    for ciclo in range(1, 26):
        print("Protocolo de control de llenado")
       
        #Prueba del sistema: Para efectos de la simulación los indices base, irán
        #aumentando en 0.4 en cada ciclo, para poder ver cómo trabaja el sistema.
    
        # En el ciclo 1 suma 0, en el ciclo 2 suma 0.4, en el ciclo 3 suma 0.8, y así.

        incremento = (ciclo - 1) * 0.4

        voltaje_alimentacion = voltaje_alimentacion_base + incremento
        rizado_tension = rizado_tension_base + incremento
        corriente_salida = corriente_salida_base + incremento

        print(f"Midiendo condiciones: Voltaje={voltaje_alimentacion}V, Rizado={rizado_tension}%, Corriente={corriente_salida}mA")

        
        #Se procede a realizar la prueba del sistema 
        
       # El voltaje de alimentación debe estar entre 9V y 30V
        if not (9 <= voltaje_alimentacion <= 30):
            print("Falla de alimentación: Voltaje fuera de rango. No se puede iniciar el sistema.")
            time.sleep(1)
       # El rizado de tension debe ser menor al 10%     
        elif rizado_tension > 10:
            print("Falla de alimentación: Rizado excedido. No se puede iniciar el sistema.")
            time.sleep(1)
       # La corriente de salida debe ser menor a 100mA     
        elif corriente_salida > 100:
            print("Falla de alimentación: Corriente excedida. No se puede iniciar el sistema.")
            time.sleep(1)
        else:

        # El nivel empieza en 0 y aumenta 5 unidades en cada ciclo
            nivel = (ciclo - 1) * 5
            
            print(f"Inicio del sistema: Empieza el trabajo del sensor (Nivel actual: {nivel}%)")
            
        #Inicio del sistema
            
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

protocolo_control_llenado()
