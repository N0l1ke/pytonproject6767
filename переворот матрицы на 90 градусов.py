import random

m1= [[random.randint(1, 99) for i in range(5)] for i in range(5)]
for row in m1:
  print(*row)
print(" ")

n = len(m1)
for i in range(n):
    for j in range(i, n):
        m1[i][j],m1[j][i] = m1[j][i], m1[i][j]
m1zerkal = [g[::-1] for g in m1]
for row in m1zerkal:
    print(*row)