# Easy mannn !
nombre = ''

while type(nombre) != int:
    nombre = input("Donner un nombre: ");
    try:
        nombre = int(nombre);
        while nombre != 0:
            nombre -=1;
            print(nombre);
    except:
        print("Ceci n'est pas un nombre")




