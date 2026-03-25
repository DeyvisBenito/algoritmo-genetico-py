from data import SALONES


def obtener_salon_por_id(salon_id):
    for salon in SALONES:
        if salon["id"] == salon_id:
            return salon
    return None


def calcular_fitness(individuo):
    penalizacion = 0

    conflictos_docente = 0
    conflictos_salon = 0
    choques_ciclo = 0
    capacidad_salon = 0
    equipamiento_salon = 0

    # Comparar cada par de genes
    for i in range(len(individuo)):
        for j in range(i + 1, len(individuo)):
            clase1 = individuo[i]
            clase2 = individuo[j]

            mismo_bloque = clase1["bloque"] == clase2["bloque"]

            if mismo_bloque and clase1["docente_id"] == clase2["docente_id"]:
                conflictos_docente += 1

            if mismo_bloque and clase1["salon"] == clase2["salon"]:
                conflictos_salon += 1

            if mismo_bloque and clase1["ciclo"] == clase2["ciclo"]:
                choques_ciclo += 1

    for clase in individuo:
        salon = obtener_salon_por_id(clase["salon"])

        if salon is not None and clase["alumnos"] > salon["capacidad"]:
            capacidad_salon += 1

        if salon is not None:
            for requisito in clase["requiere"]:
                if requisito not in salon["equipamiento"]:
                    equipamiento_salon += 1

    penalizacion += conflictos_docente * 100
    penalizacion += conflictos_salon * 100
    penalizacion += choques_ciclo * 100
    penalizacion += capacidad_salon * 30
    penalizacion += equipamiento_salon * 40

    detalle = {
        "conflictos_docente": conflictos_docente,
        "conflictos_salon": conflictos_salon,
        "choques_ciclo": choques_ciclo,
        "capacidad_salon": capacidad_salon,
        "equipamiento_salon": equipamiento_salon,
        "penalizacion_total": penalizacion
    }

    return penalizacion, detalle