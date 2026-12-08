import matplotlib.pyplot as plt
texte = "bla bla bla bla bal texte de test"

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

lettre = ["a","b","c","d","e","f","g","h","i","j","k","l","m"
          ,"n","o","p","q","r","s","t","u","v","w","x","y","z"]

x = list(range(26))
y = frequence(texte)
plt.bar(x,y, tick_label=lettre)
plt.show()
