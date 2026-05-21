# MEDIUM
age = int(input("Donner vôtre âge: "))
is_adult = False
if age > 0 and age <= 2:
    print("Bébé, seuls les adultes sont éligibles à la compétition !")
elif age >= 3 and age <= 11:
    print("Enfant, seuls les adultes sont éligibles à la compétition !")
elif age >= 12 and age <= 17:
    print("Adolescent, seuls les adultes sont éligibles à la compétition !")
elif age >= 18 and age <= 64:
    print("Adulte")
    is_adult = True
elif age > 65:
    print("Sénior, seuls les adultes sont éligibles à la compétition !")
else: 
    print("Age invalide")


if is_adult:
    answer = input("Etes-vous membre d'un club sportif ? ")
    if answer == "o":
        print("Eligible à la licence compétition !")
    else:
        print("Non éligible")
