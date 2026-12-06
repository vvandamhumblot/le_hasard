from random import randint

def donne_nombre_affiche():
    a_1 = randint(1, 9)
    a_2 = randint(0, 9)
    a_3 = randint(0, 9)

    return [a_1, a_2, a_3]

def gain(partie):
    a_1, a_2, a_3 = partie
    if a_1 == a_2 == a_3:
        return 50
    elif a_2 == a_1 + 1 and a_3 == a_2 + 1:
        return 20
    else:
        return 0 

def gain_moyen(n):
    total = 0
    for i in range(n):
        partie = donne_nombre_affiche()
        total += gain(partie)
    return total / n

tirage = donne_nombre_affiche()
print("tirage :", tirage, "gain :", gain(tirage))
print("gain moyen sur 10000 parties :", gain_moyen(10000))
    
    
