import random
from concurrent.futures import ThreadPoolExecutor

def fitness(x):
    return (x - 5) ** 2

def update_cell(data):
    left, current, right = data

    best = min([left, current, right], key=fitness)

    new_value = current + random.random() * (best - current)

    return max(-10, min(10, new_value))

def parallel_cellular():
    n = 20
    iterations = 100

    cells = [random.uniform(-10, 10) for _ in range(n)]

    with ThreadPoolExecutor(max_workers=4) as executor:

        for _ in range(iterations):
            old_cells = cells[:]

            tasks = [
                (
                    old_cells[(i - 1) % n],
                    old_cells[i],
                    old_cells[(i + 1) % n]
                )
                for i in range(n)
            ]

            cells = list(executor.map(update_cell, tasks))

    best = min(cells, key=fitness)

    print("Best Solution:", round(best, 4))
    print("Minimum Fitness:", round(fitness(best), 4))

parallel_cellular()