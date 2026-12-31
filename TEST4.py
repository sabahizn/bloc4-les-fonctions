def double(x):
    return x * 2

print(double(4))
print(double(10) + 1)

#
def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)

# EXERCICE

def prix_et_remise(prix):
    return prix, prix * 0.2

prix, remise = prix_et_remise(100)
print(prix, remise)