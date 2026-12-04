
import random

d = [[0, 2, 9, 10],
     [2, 0, 6, 4],
     [9, 6, 0, 8],
     [10, 4, 8, 0]]

n = 4
pher = [[1]*n for _ in range(n)]
best = float('inf')
route = []

for _ in range(50):
    for _ in range(5):
        path = [0]
        while len(path) < n:
            i = path[-1]
            choices = [j for j in range(n) if j not in path]
            weights = [pher[i][j]/d[i][j] for j in choices]
            path.append(random.choices(choices, weights)[0])

        cost = sum(d[path[i]][path[i+1]] for i in range(n-1)) + d[path[-1]][0]

        if cost < best:
            best, route = cost, path[:]

        for i in range(n-1):
            pher[path[i]][path[i+1]] += 1/cost

    for i in range(n):
        for j in range(n):
            pher[i][j] *= 0.9

print("Best route:", route + [0])
print("Shortest distance:", best)
