import random

appliances = [
    ("Washing Machine", 2, 2),
    ("Dishwasher", 1.5, 2),
    ("EV Charger", 3, 4),
    ("Water Heater", 2, 2),
    ("Air Conditioner", 1.5, 4)
]

prices = [
    3, 3, 3, 3, 3, 4,
    4, 5, 6, 7, 7, 6,
    6, 5, 5, 6, 7, 8,
    8, 7, 6, 5, 4, 3
]

def fitness(genes):
    load = [0] * 24
    cost = 0

    for i, start in enumerate(genes):
        power, duration = appliances[i][1:]

        for h in range(start, start + duration):
            if h >= 24:
                return 100000

            load[h] += power
            cost += power * prices[h]

    if max(load) > 8:
        return 100000 + max(load) * 100

    return cost

def crossover(p1, p2):
    point = random.randint(1, 4)
    return p1[:point] + p2[point:]

def mutation(genes):
    child = genes[:]
    i = random.randint(0, 4)
    child[i] = random.randint(0, 23 - appliances[i][2])
    return child

def gene_expression_algorithm():
    size = 30
    generations = 100

    population = [
        [random.randint(0, 23 - appliances[i][2])
         for i in range(5)]
        for _ in range(size)
    ]

    for _ in range(generations):
        population.sort(key=fitness)

        parents = population[:10]
        new_population = parents[:]

        while len(new_population) < size:
            p1, p2 = random.sample(parents, 2)

            child = crossover(p1, p2)

            if random.random() < 0.2:
                child = mutation(child)

            new_population.append(child)

        population = new_population

    best = min(population, key=fitness)

    print("Optimal Appliance Schedule:")

    for i, start in enumerate(best):
        print(
            appliances[i][0],
            "starts at:",
            start,
            ":00"
        )

    print("Minimum Electricity Cost:", fitness(best))

gene_expression_algorithm()