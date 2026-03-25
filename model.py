import random
from data import CURSOS, BLOQUES, SALONES, DOCENTES


def crear_individuo():
    individuo = []

    for curso in CURSOS:
        docente_id = curso["docente"]
        docente_info = DOCENTES[docente_id]

        gen = {
            "codigo": curso["codigo"],
            "nombre": curso["nombre"],
            "ciclo": curso["ciclo"],
            "docente_id": docente_id,
            "docente_nombre": docente_info["nombre"],
            "bloque": random.choice(BLOQUES),
            "salon": random.choice(SALONES)["id"],
            "alumnos": curso["alumnos"],
            "requiere": curso["requiere"]
        }

        individuo.append(gen)

    return individuo