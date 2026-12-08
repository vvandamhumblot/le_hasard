from random import random


N = 1000
C = 0

for i in range(N):
    x = random()
    y = random()
    if x * x + y * y < 1:
        C = C + 1
resultat = C / N
print(resultat)