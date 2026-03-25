BLOQUES = ["7-9", "9-11", "11-13", "14-16", "16-18"]

SALONES = [
    {"id": "A1", "capacidad": 40, "equipamiento": ["proyector"]},
    {"id": "LAB1", "capacidad": 25, "equipamiento": ["pc", "proyector"]},
    {"id": "A2", "capacidad": 35, "equipamiento": ["proyector"]},
]

DOCENTES = {
    "D1": {"nombre": "Docente 1"},
    "D2": {"nombre": "Docente 2"},
    "D3": {"nombre": "Docente 3"},
    "D4": {"nombre": "Docente 4"},
    "D5": {"nombre": "Docente 5"},
}

CURSOS = [
    {
        "codigo": "001",
        "nombre": "Desarrollo Humano y Profesional",
        "ciclo": 1,
        "docente": "D1",
        "alumnos": 35,
        "requiere": []
    },
    {
        "codigo": "002",
        "nombre": "Metodología de la Investigación",
        "ciclo": 1,
        "docente": "D2",
        "alumnos": 30,
        "requiere": []
    },
    {
        "codigo": "008",
        "nombre": "Algoritmos",
        "ciclo": 2,
        "docente": "D3",
        "alumnos": 28,
        "requiere": ["proyector"]
    },
    {
        "codigo": "010",
        "nombre": "Matemática Discreta",
        "ciclo": 2,
        "docente": "D4",
        "alumnos": 32,
        "requiere": []
    },
    {
        "codigo": "042",
        "nombre": "Ingeniería de Software",
        "ciclo": 9,
        "docente": "D5",
        "alumnos": 20,
        "requiere": ["proyector"]
    },
    {
        "codigo": "045",
        "nombre": "Inteligencia Artificial",
        "ciclo": 9,
        "docente": "D3",
        "alumnos": 18,
        "requiere": ["pc", "proyector"]
    },
]