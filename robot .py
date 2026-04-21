def procesar_instrucciones_robot(instrucciones: list[str]) -> tuple[int, int, int]:
    total_pasos: int = 0
    giros_izquierda: int = 0
    giros_derecha: int = 0

    for instruccion_str in instrucciones:
        instruccion_str = instruccion_str.strip().upper()
        partes = instruccion_str.split()

        if not partes:
            continue

        comando = partes[0]

        if comando == "AVANZA":
            if len(partes) == 2:
                try:
                    cantidad_pasos = int(partes[1])
                    if cantidad_pasos >= 0:
                        total_pasos += cantidad_pasos
                except ValueError:
                    pass # Ignora instrucciones de AVANZA con valor no numérico
        elif instruccion_str == "GIRA IZQUIERDA":
            giros_izquierda += 1
        elif instruccion_str == "GIRA DERECHA":
            giros_derecha += 1
            
    return total_pasos, giros_izquierda, giros_derecha

def procesar_instrucciones_robot_con_posicion(instrucciones: list[str]) -> tuple[int, int, int, tuple[int, int], str]:
    total_pasos: int = 0
    giros_izquierda: int = 0
    giros_derecha: int = 0

    x_pos: int = 0
    y_pos: int = 0
    
    direcciones_cardinales: list[str] = ["NORTE", "ESTE", "SUR", "OESTE"]
    direccion_actual_idx: int = 0 # 0:Norte, 1:Este, 2:Sur, 3:Oeste (empieza mirando al Norte)

    for instruccion_str in instrucciones:
        instruccion_str = instruccion_str.strip().upper()
        partes = instruccion_str.split()

        if not partes:
            continue

        comando = partes[0]
        
        if comando == "AVANZA":
            if len(partes) == 2:
                try:
                    cantidad_pasos = int(partes[1])
                    if cantidad_pasos >= 0:
                        total_pasos += cantidad_pasos
                        
                        if direcciones_cardinales[direccion_actual_idx] == "NORTE":
                            y_pos += cantidad_pasos
                        elif direcciones_cardinales[direccion_actual_idx] == "ESTE":
                            x_pos += cantidad_pasos
                        elif direcciones_cardinales[direccion_actual_idx] == "SUR":
                            y_pos -= cantidad_pasos
                        elif direcciones_cardinales[direccion_actual_idx] == "OESTE":
                            x_pos -= cantidad_pasos
                except ValueError:
                    pass # Ignora instrucciones de AVANZA con valor no numérico
        elif instruccion_str == "GIRA IZQUIERDA":
            giros_izquierda += 1
            direccion_actual_idx = (direccion_actual_idx - 1 + 4) % 4 # Rotación antihoraria
        elif instruccion_str == "GIRA DERECHA":
            giros_derecha += 1
            direccion_actual_idx = (direccion_actual_idx + 1) % 4 # Rotación horaria

    return total_pasos, giros_izquierda, giros_derecha, (x_pos, y_pos), direcciones_cardinales[direccion_actual_idx]


# --- Definición de los casos de prueba de tu tarea ---

# Caso 1
instrucciones_caso1: list[str] = [
    "AVANZA 10",
    "GIRA DERECHA",
    "AVANZA 5",
    "GIRA IZQUIERDA",
    "AVANZA 3"
]

# Caso 2
instrucciones_caso2: list[str] = [
    "GIRA DERECHA",
    "GIRA DERECHA",
    "GIRA DERECHA"
]

# Caso 3
instrucciones_caso3: list[str] = [
    "AVANZA 100"
]


# --- Bloque principal para ejecutar y mostrar resultados ---
if __name__ == "__main__":
    
    # --- Ejecución y resultados para el Caso 1 ---
    print("--- Caso 1: Instrucciones ---")
    print("\n".join(instrucciones_caso1))
    
    print("\n--- Resultados del Caso 1 (Problema Principal) ---")
    pasos_c1, giros_izq_c1, giros_der_c1 = procesar_instrucciones_robot(instrucciones_caso1)
    print(f"Total de pasos caminados: {pasos_c1}")
    print(f"Total de giros a la izquierda: {giros_izq_c1}")
    print(f"Total de giros a la derecha: {giros_der_c1}")
    
    print("\n--- Resultados del Caso 1 (Reto Extra) ---")
    pasos_r_c1, giros_izq_r_c1, giros_der_r_c1, (x_final_c1, y_final_c1), dir_final_c1 = procesar_instrucciones_robot_con_posicion(instrucciones_caso1)
    print(f"Posición final del robot (X, Y): ({x_final_c1}, {y_final_c1})")
    print(f"Dirección final del robot: {dir_final_c1}")
    print("=" * 50 + "\n")

    # --- Ejecución y resultados para el Caso 2 ---
    print("--- Caso 2: Instrucciones ---")
    print("\n".join(instrucciones_caso2))

    print("\n--- Resultados del Caso 2 (Problema Principal) ---")
    pasos_c2, giros_izq_c2, giros_der_c2 = procesar_instrucciones_robot(instrucciones_caso2)
    print(f"Total de pasos caminados: {pasos_c2}")
    print(f"Total de giros a la izquierda: {giros_izq_c2}")
    print(f"Total de giros a la derecha: {giros_der_c2}")

    print("\n--- Resultados del Caso 2 (Reto Extra) ---")
    pasos_r_c2, giros_izq_r_c2, giros_der_r_c2, (x_final_c2, y_final_c2), dir_final_c2 = procesar_instrucciones_robot_con_posicion(instrucciones_caso2)
    print(f"Posición final del robot (X, Y): ({x_final_c2}, {y_final_c2})")
    print(f"Dirección final del robot: {dir_final_c2}")
    print("=" * 50 + "\n")

    # --- Ejecución y resultados para el Caso 3 ---
    print("--- Caso 3: Instrucciones ---")
    print("\n".join(instrucciones_caso3))

    print("\n--- Resultados del Caso 3 (Problema Principal) ---")
    pasos_c3, giros_izq_c3, giros_der_c3 = procesar_instrucciones_robot(instrucciones_caso3)
    print(f"Total de pasos caminados: {pasos_c3}")
    print(f"Total de giros a la izquierda: {giros_izq_c3}")
    print(f"Total de giros a la derecha: {giros_der_c3}")

    print("\n--- Resultados del Caso 3 (Reto Extra) ---")
    pasos_r_c3, giros_izq_r_c3, giros_der_r_c3, (x_final_c3, y_final_c3), dir_final_c3 = procesar_instrucciones_robot_con_posicion(instrucciones_caso3)
    print(f"Posición final del robot (X, Y): ({x_final_c3}, {y_final_c3})")
    print(f"Dirección final del robot: {dir_final_c3}")
    print("=" * 50 + "\n")