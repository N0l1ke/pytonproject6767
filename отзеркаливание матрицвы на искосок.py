import random

m1= [[random.randint(1, 99) for i in range(5)] for i in range(5)]
for row in m1:
  print(*row)
print(" ")
n = len(m1)
m1zerkal = [[m1[n - 1 - j][n - 1 - c] for j in range(n)] for c in range(n)]
for row in m1zerkal:
    print(*row)