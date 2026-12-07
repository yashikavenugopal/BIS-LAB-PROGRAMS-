import random

def fitness(x):
    return x * x

def create_population(size):
    return [random.randint(0, 31) for _ in range(size)]

def selection(population):
    selected = random.sample(population, 2)
    return max(selected, key=fitness)

def crossover(p1, p2):
    b1 = format(p1, '05b')
    b2 = format(p2, '05b')
    point = random.randint(1, 4)
    child = b1[:point] + b2[point:]
    return int(child, 2)

def mutation(x):
    bits = list(format(x, '05b'))
    position = random.randint(0, 4)
    bits[position] = '1' if bits[position] == '0' else '0'
    return int(''.join(bits), 2)

def genetic_algorithm():
    population = create_population(10)
    generations = 50
    mutation_rate = 0.1

    for _ in range(generations):
        new_population = []

        while len(new_population) < 10:
            p1 = selection(population)
            p2 = selection(population)
            child = crossover(p1, p2)

            if random.random() < mutation_rate:
                child = mutation(child)

            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)

    print("Best Solution:", best)
    print("Maximum Fitness:", fitness(best))

genetic_algorithm()