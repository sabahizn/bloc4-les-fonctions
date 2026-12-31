def prix_course(compteur, heure):
    if compteur <= 0 or heure <1 or heure >= 24:
        return "Erreur"
    elif heure >= 20 or heure < 6:
            return compteur*1.5
    else:
        return compteur
assert prix_course(10,19) == 10
assert (prix_course(10,20)) == 15.0
assert (prix_course(10,5)) == 15
print("all is good")
