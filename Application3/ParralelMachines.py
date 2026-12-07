import random

processing = [3, 2, 5, 4, 3, 6, 2, 4]
deadlines = [5, 4, 8, 7, 6, 10, 5, 9]

def calculate_cost(schedule):
    completion = [0, 0, 0]
    tardiness = 0

    for machine, job in schedule:
        completion[machine] += processing[job]

        tardiness += max(
            0, completion[machine] - deadlines[job]
        )

    return tardiness

def aco():
    n = len(processing)
    ants = 20
    iterations = 100

    pheromone = [[1.0 for _ in range(3)] for _ in range(n)]

    best_schedule = None
    best_cost = float('inf')

    for _ in range(iterations):
        schedules = []

        for _ in range(ants):
            schedule = []
            machine_time = [0, 0, 0]

            jobs = list(range(n))
            random.shuffle(jobs)

            for job in jobs:
                machine = random.choices(
                    range(3),
                    weights=[pheromone[job][m] for m in range(3)]
                )[0]

                schedule.append((machine, job))
                machine_time[machine] += processing[job]

            cost = calculate_cost(schedule)
            schedules.append((schedule, cost))

            if cost < best_cost:
                best_cost = cost
                best_schedule = schedule[:]

        for i in range(n):
            for j in range(3):
                pheromone[i][j] *= 0.5

        for schedule, cost in schedules:
            amount = 1 / (1 + cost)

            for machine, job in schedule:
                pheromone[job][machine] += amount

    print("Best Schedule:")

    for machine, job in best_schedule:
        print("Job", job + 1, "-> Machine", machine + 1)

    print("Total Tardiness:", best_cost)

aco()