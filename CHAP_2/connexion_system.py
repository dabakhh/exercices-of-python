# Difficult 
id          = "technoZiz";
pswd        = "passer123";
id_input    = input("Give your id: ");
pswd_input  = ""
while len(pswd_input) < 8:
    pswd_input  = input("Give your password: ");


if id_input == id and pswd_input == pswd:
    print("Log in succesfully. Welcome !");
elif id_input == id and pswd_input != pswd:
    print("Incorrect password !");
elif id_input != id and pswd_input == pswd:
    print("Account not found !");
else:
    print("Account and password not found")
