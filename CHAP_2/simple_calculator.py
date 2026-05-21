#EXO 2
nbr_1 = int(input("Donner le nombre 1: "))
nbr_2 = int(input("Donner le nombre 2: "))

operateur = input("Donner l'opérateur: ")

if operateur == "+":
    result = (f"{nbr_1} {operateur} {nbr_2} = {nbr_1 + nbr_2}")
    print(result)
elif operateur == "-":
    result = (f"{nbr_1} {operateur} {nbr_2} = {nbr_1 - nbr_2}")
    print(result)
elif operateur == "/":
    if nbr_2 == 0:
        print("Impossible")
    else:
        result = (f"{nbr_1} {operateur} {nbr_2} = {nbr_1 / nbr_2}")
        print(result)
elif operateur == "*":
    result = (f"{nbr_1} {operateur} {nbr_2} = {nbr_1 * nbr_2}")
    print(result)

else:
    print("Opérateur introuvable")



