from genetic import ejecutar_algoritmo_genetico
from graphic import graficar_fitness


def mostrar_individuo(individuo, titulo="HORARIO"):
    print(f"\n{titulo}\n")
    print(f"{'COD':<6}{'CURSO':<35}{'CICLO':<8}{'DOCENTE':<15}{'BLOQUE':<10}{'SALON':<10}")
    print("-" * 95)

    for gen in individuo:
        print(
            f"{gen['codigo']:<6}"
            f"{gen['nombre']:<35}"
            f"{gen['ciclo']:<8}"
            f"{gen['docente_nombre']:<15}"
            f"{gen['bloque']:<10}"
            f"{gen['salon']:<10}"
        )


def mostrar_detalle(solucion, titulo="DETALLE"):
    print(f"\n{titulo}")
    print("-" * 30)
    for clave, valor in solucion["detalle"].items():
        print(f"{clave}: {valor}")


def pedir_metodo_seleccion():
    while True:
        print("\n=== MENU DE SELECCION ===")
        print("1. Torneo")
        print("2. Ruleta")
        print("3. Ranking")

        opcion = input("Seleccione un metodo de seleccion (1-3): ").strip()

        if opcion == "1":
            return "torneo"
        elif opcion == "2":
            return "ruleta"
        elif opcion == "3":
            return "ranking"
        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    tamano_poblacion = 10
    generaciones = 50
    prob_mutacion = 0.3
    limite_sin_mejora = 10
    k_torneo = 3

    metodo_seleccion = pedir_metodo_seleccion()

    mejor, historial, generaciones_ejecutadas = ejecutar_algoritmo_genetico(
        tamano_poblacion=tamano_poblacion,
        generaciones=generaciones,
        prob_mutacion=prob_mutacion,
        limite_sin_mejora=limite_sin_mejora,
        metodo_seleccion=metodo_seleccion,
        k_torneo=k_torneo
    )

    print("\nRESULTADO FINAL")
    print("=" * 40)
    print(f"METODO DE SELECCION: {metodo_seleccion}")
    print(f"MEJOR FITNESS ENCONTRADO: {mejor['fitness']}")
    print(f"GENERACIONES EJECUTADAS: {generaciones_ejecutadas}")

    mostrar_individuo(mejor["individuo"], "MEJOR HORARIO ENCONTRADO")
    mostrar_detalle(mejor, "DETALLE DEL MEJOR HORARIO")

    print("\nHISTORIAL DE FITNESS")
    print(historial)

    graficar_fitness(historial)