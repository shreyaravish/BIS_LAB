
import random

n = 5
x = [random.uniform(-10, 10) for _ in range(n)]
v = [0] * n
pbest = x[:]
gbest = min(x, key=lambda a: a*a)

for _ in range(50):
    for i in range(n):
        v[i] = 0.5*v[i] + 2*random.random()*(pbest[i]-x[i]) + 2*random.random()*(gbest-x[i])
        x[i] += v[i]

        if x[i]**2 < pbest[i]**2:
            pbest[i] = x[i]

    gbest = min(pbest, key=lambda a: a*a)

print("Best solution:", round(gbest, 4))
print("Minimum value:", round(gbest**2, 4))
