from random import randint
d = randint(1, 6)
if d <= 6:
    u = randint(1, 10)
else:
    u = randint(1, 20)
if u <= 1:
    print("tu a gagné !!!")
else:
    print("tu a perdu") 