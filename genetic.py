import random
import copy
from model import crear_individuo
from fitness import calcular_fitness
from data import BLOQUES, SALONES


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


def evaluar_individuo(individuo):
    fitness, detalle = calcular_fitness(individuo)

    return {
        "individuo": individuo,
        "fitness": fitness,
        "detalle": detalle
    }


def seleccion_torneo(poblacion, k=3):
    participantes = random.sample(poblacion, k)
    ganador = participantes[0]

    for participante in participantes:
        if participante["fitness"] < ganador["fitness"]:
            ganador = participante

    return ganador


def seleccion_ruleta(poblacion):
    pesos = []

    for individuo in poblacion:
        peso = 1 / (1 + individuo["fitness"])
        pesos.append(peso)

    total_pesos = sum(pesos)
    valor_aleatorio = random.uniform(0, total_pesos)

    acumulado = 0
    for i in range(len(poblacion)):
        acumulado += pesos[i]
        if acumulado >= valor_aleatorio:
            return poblacion[i]

    return poblacion[-1]


def seleccion_ranking(poblacion):
    poblacion_ordenada = sorted(poblacion, key=lambda x: x["fitness"])

    n = len(poblacion_ordenada)
    pesos = []

    for i in range(n):
        peso = n - i
        pesos.append(peso)

    total_pesos = sum(pesos)
    valor_aleatorio = random.uniform(0, total_pesos)

    acumulado = 0
    for i in range(n):
        acumulado += pesos[i]
        if acumulado >= valor_aleatorio:
            return poblacion_ordenada[i]

    return poblacion_ordenada[-1]


def seleccionar_padre(poblacion, metodo="torneo", k=3):
    if metodo == "torneo":
        return seleccion_torneo(poblacion, k)
    elif metodo == "ruleta":
        return seleccion_ruleta(poblacion)
    elif metodo == "ranking":
        return seleccion_ranking(poblacion)
    else:
        raise ValueError("Metodo de seleccion no valido. Use: torneo, ruleta o ranking.")


def cruzar_padres(padre1, padre2):
    genes_padre1 = padre1["individuo"]
    genes_padre2 = padre2["individuo"]

    if len(genes_padre1) != len(genes_padre2):
        raise ValueError("Los padres deben tener la misma cantidad de genes")

    punto_corte = random.randint(1, len(genes_padre1) - 1)

    hijo = genes_padre1[:punto_corte] + genes_padre2[punto_corte:]

    return evaluar_individuo(hijo), punto_corte


def mutar_individuo(solucion):
    individuo_mutado = copy.deepcopy(solucion["individuo"])

    indice_gen = random.randint(0, len(individuo_mutado) - 1)
    tipo_mutacion = random.choice(["bloque", "salon"])

    if tipo_mutacion == "bloque":
        nuevo_bloque = random.choice(BLOQUES)
        individuo_mutado[indice_gen]["bloque"] = nuevo_bloque
    else:
        nuevo_salon = random.choice(SALONES)["id"]
        individuo_mutado[indice_gen]["salon"] = nuevo_salon

    return evaluar_individuo(individuo_mutado), indice_gen, tipo_mutacion


def generar_nueva_poblacion(poblacion, tamano_poblacion, prob_mutacion=0.3, metodo_seleccion="torneo", k_torneo=3):
    nueva_poblacion = []

    while len(nueva_poblacion) < tamano_poblacion:
        padre1 = seleccionar_padre(poblacion, metodo_seleccion, k_torneo)
        padre2 = seleccionar_padre(poblacion, metodo_seleccion, k_torneo)

        hijo, _ = cruzar_padres(padre1, padre2)

        if random.random() < prob_mutacion:
            hijo, _, _ = mutar_individuo(hijo)

        nueva_poblacion.append(hijo)

    return nueva_poblacion


def ejecutar_algoritmo_genetico(
    tamano_poblacion,
    generaciones,
    prob_mutacion=0.3,
    limite_sin_mejora=10,
    metodo_seleccion="torneo",
    k_torneo=3
):
    poblacion = crear_poblacion(tamano_poblacion)

    mejor_global = obtener_mejor_individuo(poblacion)
    historial_fitness = [mejor_global["fitness"]]

    generaciones_sin_mejora = 0
    generaciones_ejecutadas = 0

    for generacion in range(1, generaciones + 1):
        poblacion = generar_nueva_poblacion(
            poblacion,
            tamano_poblacion,
            prob_mutacion,
            metodo_seleccion,
            k_torneo
        )

        mejor_generacion = obtener_mejor_individuo(poblacion)
        historial_fitness.append(mejor_generacion["fitness"])
        generaciones_ejecutadas = generacion

        if mejor_generacion["fitness"] < mejor_global["fitness"]:
            mejor_global = mejor_generacion
            generaciones_sin_mejora = 0
        else:
            generaciones_sin_mejora += 1

        print(f"Generacion {generacion}: mejor fitness = {mejor_generacion['fitness']}")

        if mejor_global["fitness"] == 0:
            print("Se encontro una solucion optima.")
            break

        if generaciones_sin_mejora >= limite_sin_mejora:
            print(f"Se detuvo por estancamiento: {limite_sin_mejora} generaciones sin mejora.")
            break

    return mejor_global, historial_fitness, generaciones_ejecutadas