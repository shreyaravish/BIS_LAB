
import random

cells = [random.randint(-10, 10) for _ in range(10)]

for _ in range(20):
    new = cells[:]

    for i in range(10):
        neighbors = [cells[i]]

        if i > 0:
            neighbors.append(cells[i-1])
        if i < 9:
            neighbors.append(cells[i+1])

        new[i] = min(neighbors, key=lambda x: x*x)

    cells = new

best = min(cells, key=lambda x: x*x)

print("Final cells:", cells)
print("Best solution:", best)
print("Minimum value:", best*best)
