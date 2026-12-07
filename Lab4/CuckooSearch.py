import random
import math

def fitness(x):
    return (x - 5) ** 2

def levy_flight():
    beta = 1.5

    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (
            math.gamma((1 + beta) / 2)
            * beta * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / beta))

def cuckoo_search():
    n = 20
    iterations = 100
    pa = 0.25

    nests = [random.uniform(-10, 10) for _ in range(n)]
    best = min(nests, key=fitness)

    for _ in range(iterations):
        for i in range(n):
            candidate = nests[i] + 0.1 * levy_flight()
            candidate = max(-10, min(10, candidate))

            j = random.randint(0, n - 1)

            if fitness(candidate) < fitness(nests[j]):
                nests[j] = candidate

            if fitness(candidate) < fitness(best):
                best = candidate

        count = int(pa * n)
        worst = sorted(
            range(n),
            key=lambda i: fitness(nests[i]),
            reverse=True
        )[:count]

        for i in worst:
            nests[i] = random.uniform(-10, 10)

        current_best = min(nests, key=fitness)

        if fitness(current_best) < fitness(best):
            best = current_best

    print("Best Solution:", round(best, 4))
    print("Minimum Fitness:", round(fitness(best), 4))

cuckoo_search()