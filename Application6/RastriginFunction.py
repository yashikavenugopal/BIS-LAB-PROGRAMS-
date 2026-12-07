import random
import math
from concurrent.futures import ThreadPoolExecutor

n = 10

def rastrigin(x):
    return 10 * n + sum(
        value ** 2 - 10 * math.cos(2 * math.pi * value)
        for value in x
    )

def update_cell(data):
    left, current, right = data

    best = min([left, current, right], key=rastrigin)

    new_position = [
        current[i] + random.random() * (best[i] - current[i])
        for i in range(n)
    ]

    return [
        max(-5.12, min(5.12, value))
        for value in new_position
    ]

def parallel_cellular():
    size = 30
    iterations = 200

    cells = [
        [random.uniform(-5.12, 5.12) for _ in range(n)]
        for _ in range(size)
    ]

    with ThreadPoolExecutor(max_workers=4) as executor:

        for _ in range(iterations):
            old = [x[:] for x in cells]

            tasks = [
                (
                    old[(i - 1) % size],
                    old[i],
                    old[(i + 1) % size]
                )
                for i in range(size)
            ]

            cells = list(executor.map(update_cell, tasks))

    best = min(cells, key=rastrigin)

    print("Best Solution:", [round(x, 4) for x in best])
    print("Minimum Fitness:", round(rastrigin(best), 4))

parallel_cellular()