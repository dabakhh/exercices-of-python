# With continue
# CONFUSION WITH CLA
nombre = ''

while type(nombre) != int:
    nombre = input("Donner un nombre: ")
    try:
        nombre = int(nombre)
        count = 1
        while count < 11:
            if (nombre * count) % 5 == 0:  # ← vérification EN PREMIER
                print(f"{'':>15} [multiple de 5 sauté]")
                count += 1
                continue                    # ← on repart au début de la boucle
            print(f"{nombre} * {count} = {nombre * count}")
            count += 1
    except:
        print("Ceci n'est pas un nombre")