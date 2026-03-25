from genetic import crear_poblacion, obtener_mejor_individuo


def mostrar_individuo(individuo):
    print("\nHORARIO\n")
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


if __name__ == "__main__":
    tamano_poblacion = 10

    poblacion = crear_poblacion(tamano_poblacion)
    mejor = obtener_mejor_individuo(poblacion)

    print(f"\nPOBLACION GENERADA: {tamano_poblacion}")
    print(f"MEJOR FITNESS: {mejor['fitness']}")

    mostrar_individuo(mejor["individuo"])

    print("\nDETALLE DEL MEJOR FITNESS")
    print("-" * 30)
    for clave, valor in mejor["detalle"].items():
        print(f"{clave}: {valor}")