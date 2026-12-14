from random import randint

mas2 = [[randint(0, 100) for i in range(5)] for i in range(5)]
a = len(mas2)
for i in range(a):
  mas2[i][i], mas2[i][a - 1 - i] = mas2[i][a - 1 - i], mas2[i][i]
print('\n'.join([' '.join(map(str, row)) for row in mas2]))
