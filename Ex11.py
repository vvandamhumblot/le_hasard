def compte(lettre,texte):
    compteur = 0
    for L in texte.lower():
        if L == lettre.lower():
            compteur = compteur + 1
    return compteur