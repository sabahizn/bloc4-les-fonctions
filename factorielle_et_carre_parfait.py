def factorielle(n):
    resultat = 1
    for i in range(1, 1+n):
        resultat = resultat * i
    return resultat
print(factorielle(5))
def est_carre_parfait(n):
    i = 0
    while i * i == n:
         i = i + 1
    return i * i == n
print(est_carre_parfait(49))