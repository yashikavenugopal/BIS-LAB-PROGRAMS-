import random
import math

cities = [
    (0, 0), (2, 3), (4, 2),
    (5, 5), (7, 3), (3, 7)
]

def distance(a, b):
    return math.sqrt(
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2
    )

def route_distance(route):
    total = 0
    for i in range(len(route)):
        total += distance(
            cities[route[i]],
            cities[route[(i + 1) % len(route)]]
        )
    return total

def create_population(size):
    return [
        random.sample(range(1, len(cities)), len(cities) - 1)
        for _ in range(size)
    ]

def crossover(p1, p2):
    point = random.randint(1, len(p1) - 1)
    child = p1[:point]
    child += [x for x in p2 if x not in child]
    return child

def mutate(route):
    route = route[:]
    i, j = random.sample(range(len(route)), 2)
    route[i], route[j] = route[j], route[i]
    return route

def genetic_algorithm():
    population = create_population(30)

    for _ in range(100):
        population.sort(key=route_distance)
        parents = population[:10]
        new_population = parents[:]

        while len(new_population) < 30:
            p1, p2 = random.sample(parents, 2)
            child = crossover(p1, p2)

            if random.random() < 0.2:
                child = mutate(child)

            new_population.append(child)

        population = new_population

    best = min(population, key=route_distance)
    total = route_distance(best)

    print("Best Route:", [0] + best + [0])
    print("Total Distance:", round(total, 2), "km")

    if total <= 15:
        print("Battery Constraint: Satisfied")
    else:
        print("Battery Constraint: Not Satisfied")

genetic_algorithm()