import random

edges = [
    (0, 1, 4), (0, 2, 3),
    (1, 2, 2), (1, 3, 5),
    (2, 3, 3), (2, 4, 6),
    (3, 4, 2), (3, 5, 4),
    (4, 5, 3), (0, 5, 8)
]

n = 6

def fitness(solution):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    cost = 0
    count = 0

    selected = [
        edges[i] for i in range(len(edges))
        if solution[i] == 1
    ]

    selected.sort(key=lambda x: x[2])

    for u, v, w in selected:
        a = find(u)
        b = find(v)

        if a != b:
            parent[a] = b
            cost += w
            count += 1

    if count != n - 1:
        return 10000

    return cost

def cuckoo_search():
    size = len(edges)
    nests = [
        [random.randint(0, 1) for _ in range(size)]
        for _ in range(20)
    ]

    best = min(nests, key=fitness)

    for _ in range(100):
        for i in range(len(nests)):
            new_solution = nests[i][:]

            for j in range(size):
                if random.random() < 0.2:
                    new_solution[j] = 1 - new_solution[j]

            if fitness(new_solution) < fitness(nests[i]):
                nests[i] = new_solution

            if fitness(new_solution) < fitness(best):
                best = new_solution[:]

        worst = sorted(
            range(len(nests)),
            key=lambda i: fitness(nests[i]),
            reverse=True
        )[:5]

        for i in worst:
            nests[i] = [
                random.randint(0, 1) for _ in range(size)
            ]

    print("Selected Fiber Links:")

    for i in range(size):
        if best[i] == 1:
            print(edges[i])

    print("Minimum Network Cost:", fitness(best))

cuckoo_search()