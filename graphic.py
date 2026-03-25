import matplotlib.pyplot as plt


def graficar_fitness(historial):
    generaciones = list(range(len(historial)))

    plt.figure(figsize=(10, 5))
    plt.plot(generaciones, historial, marker='o')
    plt.title("Evolucion del Fitness")
    plt.xlabel("Generaciones")
    plt.ylabel("Fitness")
    plt.grid(True)
    plt.tight_layout()
    plt.show()