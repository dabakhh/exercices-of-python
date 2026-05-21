# EASYYY !
count = 0
nombre = True
while type(nombre) != int:
    count += 1;
    nombre = input("Donner un nombre entre 1 et 10: ");
    try:
        nombre = int(nombre);
        if nombre >= 1 and nombre <= 10:
            print(f"Merci ! Vous avez entré {nombre} en {count} tentatives");
        else: 
            print("Ce nombre n'est pas entre 1 et 10")
            nombre = False;
    except:
        print("Ceci n'est pas un nombre");
