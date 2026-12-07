import random

def fitness(x):
    return (x - 5) ** 2

def gwo():
    n = 20
    iterations = 100

    wolves = [random.uniform(-10, 10) for _ in range(n)]

    for t in range(iterations):
        wolves.sort(key=fitness)

        alpha = wolves[0]
        beta = wolves[1]
        delta = wolves[2]

        a = 2 - 2 * t / iterations

        new_wolves = []

        for x in wolves:
            positions = []

            for leader in [alpha, beta, delta]:
                r1 = random.random()
                r2 = random.random()

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader - x)
                X = leader - A * D

                positions.append(X)

            new_x = sum(positions) / 3
            new_x = max(-10, min(10, new_x))

            new_wolves.append(new_x)

        wolves = new_wolves

    best = min(wolves, key=fitness)

    print("Best Solution:", round(best, 4))
    print("Minimum Fitness:", round(fitness(best), 4))

gwo()