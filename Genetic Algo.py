
import random

p = [random.randint(0, 31) for _ in range(6)]

for _ in range(50):
    p.sort(key=lambda x: x*x, reverse=True)
    new = p[:2]

    while len(new) < 6:
        a, b = random.choices(p[:4], k=2)
        c = (a + b) // 2
        if random.random() < 0.1:
            c = random.randint(0, 31)
        new.append(c)

    p = new

best = max(p, key=lambda x: x*x)
print("Best solution:", best)
print("Maximum fitness:", best*best)
