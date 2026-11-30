from random import randint

liste_eleves = ["eleve1", "eleve2", "eleve3", "eleve4", "eleve5", "eleve6", "eleve7", "eleve8", "eleve9", "eleve10", "eleve11", "eleve12", "eleve13",
                "eleve14", "eleve15", "eleve16", "eleve17", "eleve18", "eleve19", "eleve20", "eleve21", "eleve22", "eleve23", "eleve24", "eleve25", "eleve26"]


for i in range (13):
    print("groupe", i)
    for w in range (2):
        r = randint(0, len(liste_eleves) - 1)
        print(liste_eleves[r])
        liste_eleves.pop(r)
