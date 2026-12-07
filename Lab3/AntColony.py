import random
import math

def distance(a, b):
    return math.sqrt(
        (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    )

def calculate_distance(route, dist):
    total = 0
    for i in range(len(route)):
        total += dist[route[i]][route[(i + 1) % len(route)]]
    return total

def choose_city(current, unvisited, pheromone, dist):
    probabilities = []

    for city in unvisited:
        value = pheromone[current][city] ** 1
        value *= (1 / dist[current][city]) ** 2
        probabilities.append(value)

    return random.choices(
        unvisited, weights=probabilities, k=1
    )[0]

def aco():
    cities = [
        (0, 0),
        (2, 4),
        (5, 2),
        (6, 6),
        (8, 3)
    ]

    n = len(cities)
    ants = 10
    iterations = 100
    evaporation = 0.5
    Q = 100

    dist = [
        [distance(cities[i], cities[j]) for j in range(n)]
        for i in range(n)
    ]

    pheromone = [[1.0 for _ in range(n)] for _ in range(n)]

    best_route = None
    best_distance = float('inf')

    for _ in range(iterations):
        routes = []

        for _ in range(ants):
            start = random.randint(0, n - 1)
            route = [start]
            unvisited = list(range(n))
            unvisited.remove(start)

            while unvisited:
                next_city = choose_city(
                    route[-1], unvisited, pheromone, dist
                )
                route.append(next_city)
                unvisited.remove(next_city)

            length = calculate_distance(route, dist)
            routes.append((route, length))

            if length < best_distance:
                best_distance = length
                best_route = route[:]

        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - evaporation)

        for route, length in routes:
            amount = Q / length

            for i in range(n):
                a = route[i]
                b = route[(i + 1) % n]
                pheromone[a][b] += amount
                pheromone[b][a] += amount

    print("Best Route:", best_route + [best_route[0]])
    print("Shortest Distance:", round(best_distance, 4))

aco()