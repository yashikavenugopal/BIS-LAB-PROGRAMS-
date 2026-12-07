import random

def gene_expression(genes):
    binary = ''.join(map(str, genes))
    return int(binary, 2)

def fitness(genes):
    x = gene_expression(genes)
    return x * x

def create_population(size, length):
    return [
        [random.randint(0, 1) for _ in range(length)]
        for _ in range(size)
    ]

def selection(population):
    selected = random.sample(population, 2)
    return max(selected, key=fitness)

def crossover(p1, p2):
    point = random.randint(1, len(p1) - 1)
    child = p1[:point] + p2[point:]
    return child

def mutation(genes, rate):
    child = genes[:]

    for i in range(len(child)):
        if random.random() < rate:
            child[i] = 1 - child[i]

    return child

def gene_expression_algorithm():
    population_size = 20
    gene_length = 5
    generations = 100
    mutation_rate = 0.05

    population = create_population(
        population_size, gene_length
    )

    for _ in range(generations):
        new_population = []

        while len(new_population) < population_size:
            p1 = selection(population)
            p2 = selection(population)

            child = crossover(p1, p2)
            child = mutation(child, mutation_rate)

            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)

    print("Best Genetic Sequence:", best)
    print("Expressed Solution:", gene_expression(best))
    print("Maximum Fitness:", fitness(best))

gene_expression_algorithm()