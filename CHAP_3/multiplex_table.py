# MEDIUMMM !
# Without continue
nombre = ''

while type(nombre) != int: 
    nombre = input("Donner un nombre: ");
    try: #essaie d'exécuter ces instructions et si ça ne marche pas essaie l'exception.
        nombre = int(nombre);
        count = 1;
        while count < 11: #vérifie avant d'entrer dans la boucle
            print(f"{nombre} * {count} = {nombre * count}"); # renvoie 1 * 4 = 4
            count += 1; # count = 5
            if ((nombre * count) % 5 == 0): # 1 * 5 est multiple de 5
                print("------ continue ------");
                count +=1; # --Black Beast 🏴‍☠️ # count = 6
                # continue
    except:
        print("Ceci n'est pas un nombre")


