def compte(lettre,texte):
    compteur = 0
    for L in texte.lower():
        if L == lettre.lower():
            compteur = compteur + 1
    return compteur

def frequence(texte):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    resultat = []
    total = len(texte)
    for lettre in alphabet:
        if total == 0:
            freq = 0.0
        else:
            freq = compte(lettre,texte)
        resultat.append(freq)
    return resultat

print(frequence("bla bla bla shhh"))