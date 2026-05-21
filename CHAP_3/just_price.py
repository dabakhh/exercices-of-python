import random
nombre = random.randint(1, 100);
essai = 0
print(nombre)
response = True;
while response != nombre:
    essai += 1;
    if essai == 7:
        print(f"Game over ! Vous avez fait {essai} essais. \n La bonne réponse est: {nombre}")
        break;
    
    response = input("Donner un nombre: ");
    try:
        response = int(response)
        if response < nombre:
            print("Plus petit! Essayez un nombre plus grand.");
        elif response > nombre:
            print("Plus grand! Essayez un nombre plus petit.");
        else:
            print(f"Bravooo ! {response} est bel et bien égal à {nombre}");
    
    except:
        if response == "q":

            print("Partie abandonnée ! Vous pouvez recommencer.")
            print(f"La bonne réponse est: {nombre}")
            break;
        else: 
            print(f"Vous avez entré {response}");
            

