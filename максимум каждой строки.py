import random

m1 = [[random.randint(1, 99) for i in range(5)] for i in range(5)]
for row in m1:
  print(*row)
print(" ")
result = [0]*5
n = len(m1)
for i in range(n):
    g = m1[i][0]
    for j in range(n):
        if g<m1[i][j]:
            g = m1[i][j]
    result[i] = g
print(result)