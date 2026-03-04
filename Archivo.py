from datetime import datetime

usuario = "Invitado"
journal = {
    "pensamientos": [],
    "gustos": [],
    "notas_bienestar": []
}


def registrar_pensamiento():
    texto = input("Escribe tu pensamiento: ").strip()
    if not texto:
        print("No se guardo: texto vacio.\n")
        return

    journal["pensamientos"].append(
        {"texto": texto, "fecha": datetime.now().strftime("%Y-%m-%d %H:%M")}
    )
    print("Pensamiento guardado.\n")


def registrar_gusto():
    gusto = input("Escribe un gusto o interes: ").strip()
    if not gusto:
        print("No se guardo: texto vacio.\n")
        return

    journal["gustos"].append(
        {"descripcion": gusto, "fecha": datetime.now().strftime("%Y-%m-%d %H:%M")}
    )
    print("Gusto guardado.\n")


def registrar_nota_bienestar():
    entrada = input("Ingresa una nota de bienestar (1 a 5): ").strip()

    if not entrada.isdigit():
        print("Entrada invalida. Debe ser un numero entero.\n")
        return

    nota = int(entrada)
    if nota < 1 or nota > 5:
        print("Rango invalido. Usa valores entre 1 y 5.\n")
        return

    journal["notas_bienestar"].append(nota)
    print("Nota registrada.\n")


def ver_promedio_bienestar():
    notas = journal["notas_bienestar"]
    if not notas:
        print("No hay notas registradas.\n")
        return

    promedio = sum(notas) / len(notas)
    print(f"Promedio de bienestar: {promedio:.2f}\n")


def ver_resumen():
    print("\n--- Resumen del Journal ---")
    print(f"Usuario: {usuario}")
    print(f"Pensamientos registrados: {len(journal['pensamientos'])}")
    print(f"Gustos registrados: {len(journal['gustos'])}")
    print(f"Notas de bienestar: {len(journal['notas_bienestar'])}")

    if journal["pensamientos"]:
        ultimo = journal["pensamientos"][-1]
        print(f"Ultimo pensamiento: {ultimo['texto']} ({ultimo['fecha']})")

    if journal["gustos"]:
        ultimo = journal["gustos"][-1]
        print(f"Ultimo gusto: {ultimo['descripcion']} ({ultimo['fecha']})")

    print("")


def ver_ultimos_registros():
    print("\n--- Ultimos registros ---")
    if journal["pensamientos"]:
        ultimo_pensamiento = journal["pensamientos"][-1]
        print(
            f"Pensamiento: {ultimo_pensamiento['texto']} "
            f"({ultimo_pensamiento['fecha']})"
        )
    else:
        print("Pensamiento: sin registros.")

    if journal["gustos"]:
        ultimo_gusto = journal["gustos"][-1]
        print(f"Gusto: {ultimo_gusto['descripcion']} ({ultimo_gusto['fecha']})")
    else:
        print("Gusto: sin registros.")

    if journal["notas_bienestar"]:
        print(f"Ultima nota de bienestar: {journal['notas_bienestar'][-1]}")
    else:
        print("Ultima nota de bienestar: sin registros.")
    print("")


def mostrar_menu():
    print("===== Journal y Planificador =====")
    print("1. Registrar Pensamiento")
    print("2. Registrar Gusto")
    print("3. Registrar Nota de Bienestar")
    print("4. Ver Promedio de Bienestar")
    print("5. Ver Resumen del Journal")
    print("6. Ver Ultimos Registros")
    print("7. Salir")


def main():
    global usuario
    nombre = input("Ingresa tu nombre: ").strip()
    if nombre:
        usuario = nombre

    opcion = ""
    while opcion != "7":
        mostrar_menu()
        opcion = input("Selecciona una opcion: ").strip()

        if opcion == "1":
            registrar_pensamiento()
        elif opcion == "2":
            registrar_gusto()
        elif opcion == "3":
            registrar_nota_bienestar()
        elif opcion == "4":
            ver_promedio_bienestar()
        elif opcion == "5":
            ver_resumen()
        elif opcion == "6":
            ver_ultimos_registros()
        elif opcion == "7":
            print("Hasta luego.")
        else:
            print("Opcion invalida. Intenta de nuevo.\n")


if __name__ == "__main__":
    main()
