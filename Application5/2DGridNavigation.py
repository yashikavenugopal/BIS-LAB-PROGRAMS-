import random
import math

start = (0, 0)
goal = (9, 9)

obstacles = {
    (2, 2), (2, 3), (3, 3),
    (4, 5), (5, 5), (6, 5),
    (7, 7)
}

def fitness(path):
    penalty = 0
    previous = start

    for point in path:
        x = max(0, min(9, round(point[0])))
        y = max(0, min(9, round(point[1])))

        if (x, y) in obstacles:
            penalty += 100

        penalty += math.dist(previous, (x, y))
        previous = (x, y)

    penalty += math.dist(previous, goal)

    return penalty

def gwo():
    n = 20
    iterations = 100
    dimension = 2

    wolves = [
        [[random.uniform(0, 9), random.uniform(0, 9)]
         for _ in range(5)]
        for _ in range(n)
    ]

    for t in range(iterations):
        wolves.sort(key=fitness)

        alpha = wolves[0]
        beta = wolves[1]
        delta = wolves[2]

        a = 2 - 2 * t / iterations

        new_wolves = []

        for wolf in wolves:
            new_path = []

            for i in range(5):
                position = []

                for d in range(dimension):
                    values = []

                    for leader in [alpha, beta, delta]:
                        r1 = random.random()
                        r2 = random.random()

                        A = 2 * a * r1 - a
                        C = 2 * r2

                        D = abs(C * leader[i][d] - wolf[i][d])
                        values.append(
                            leader[i][d] - A * D
                        )

                    position.append(
                        max(0, min(9, sum(values) / 3))
                    )

                new_path.append(position)

            new_wolves.append(new_path)

        wolves = new_wolves

    best = min(wolves, key=fitness)

    path = [start]

    for point in best:
        cell = (
            max(0, min(9, round(point[0]))),
            max(0, min(9, round(point[1])))
        )

        if cell not in obstacles and cell != path[-1]:
            path.append(cell)

    path.append(goal)

    print("Best Path:", path)
    print("Path Fitness:", round(fitness(best), 2))

gwo()