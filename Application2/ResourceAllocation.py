import random

returns = [5, 7, 6, 8, 4, 9, 5, 6]
budget = 100000

def fitness(x):
    return sum(
        returns[i] * (x[i] ** 0.5)
        for i in range(8)
    )

def pso():
    n = 20
    iterations = 100

    positions = [
        [random.uniform(1000, 20000) for _ in range(8)]
        for _ in range(n)
    ]

    velocities = [
        [random.uniform(-100, 100) for _ in range(8)]
        for _ in range(n)
    ]

    for i in range(n):
        total = sum(positions[i])
        positions[i] = [
            x * budget / total for x in positions[i]
        ]

    pbest = [p[:] for p in positions]
    gbest = max(pbest, key=fitness)[:]

    for _ in range(iterations):
        for i in range(n):
            for j in range(8):
                r1 = random.random()
                r2 = random.random()

                velocities[i][j] = (
                    0.7 * velocities[i][j]
                    + 1.5 * r1 * (pbest[i][j] - positions[i][j])
                    + 1.5 * r2 * (gbest[j] - positions[i][j])
                )

                positions[i][j] += velocities[i][j]
                positions[i][j] = max(1000, positions[i][j])

            total = sum(positions[i])

            positions[i] = [
                x * budget / total for x in positions[i]
            ]

            if fitness(positions[i]) > fitness(pbest[i]):
                pbest[i] = positions[i][:]

            if fitness(pbest[i]) > fitness(gbest):
                gbest = pbest[i][:]

    print("Budget Allocation:")
    for i, value in enumerate(gbest):
        print("Channel", i + 1, ":", round(value, 2))

    print("Total Budget:", round(sum(gbest), 2))
    print("Maximum Conversions:", round(fitness(gbest), 2))

pso()