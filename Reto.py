"""
Programa: Evaluador de presión arterial
Descripción:
    El programa pide al usuario su presión sistólica y diastólica,
    valida que los datos sean correctos y muestra si la presión es:
    - Baja
    - Normal
    - Alta
Autor: Camilo Jose Delgado 
"""

def leer_entero_positivo(mensaje, minimo=1, maximo=300):
    """
    Lee un número entero desde teclado y verifica que esté
    en un rango fisiológico razonable.
    """
    while True:
        try:
            valor = int(input(mensaje))

            if valor < minimo:
                print(f"El valor debe ser mayor o igual que {minimo}. Intente de nuevo.\n")
                continue
            if valor > maximo:
                print(f"El valor parece fuera de un rango fisiológico (>{maximo}). Intente de nuevo.\n")
                continue

            return valor
        
        except ValueError:
            print("Entrada no válida. Ingrese solo números enteros.\n")


def clasificar_presion(sistolica, diastolica):
    """
    Clasifica la presión arterial de acuerdo con los rangos:
        - Sistólica < 90 o Diastólica < 60  -> Baja
        - Sistólica ≤ 120 y Diastólica ≤ 80 -> Normal
        - Sistólica > 120 o Diastólica > 80 -> Alta
    Devuelve un texto con la clasificación.
    """
    if sistolica < 90 or diastolica < 60:
        return "PELIGRO: Tienes presión baja."
    elif sistolica <= 120 and diastolica <= 80:
        return "Presión normal."
    else:
        return "ALERTA: Tienes presión alta."


def main():
    print("Evaluador de presión arterial\n")

    sistolica = leer_entero_positivo(
        "Por favor, ingrese su presión sistólica (mmHg): ",
        minimo=50,
        maximo=250
    )
    diastolica = leer_entero_positivo(
        "Por favor, ingrese su presión diastólica (mmHg): ",
        minimo=30,
        maximo=150
    )

    resultado = clasificar_presion(sistolica, diastolica)

    print("\nResultados:")
    print(f"  Presión sistólica:  {sistolica} mmHg")
    print(f"  Presión diastólica: {diastolica} mmHg")
    print(f"\n=> {resultado}\n")


if __name__ == "__main__":
    main()
