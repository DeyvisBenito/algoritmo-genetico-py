from model import crear_individuo
from fitness import calcular_fitness


def crear_poblacion(tamano):
    poblacion = []

    for _ in range(tamano):
        individuo = crear_individuo()
        fitness, detalle = calcular_fitness(individuo)

        poblacion.append({
            "individuo": individuo,
            "fitness": fitness,
            "detalle": detalle
        })

    return poblacion


def obtener_mejor_individuo(poblacion):
    mejor = poblacion[0]

    for candidato in poblacion:
        if candidato["fitness"] < mejor["fitness"]:
            mejor = candidato

    return mejor