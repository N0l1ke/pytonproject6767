import random

m1= [[random.randint(1, 99) for i in range(5)] for i in range(5)]
for row in m1:
  print(*row)
print(" ")
n = len(m1)
m1zerkal = [row[::-1] for row in m1]
for row in m1zerkal:
    print(*row)