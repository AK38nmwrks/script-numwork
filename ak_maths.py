def afficher_formules(niveau, formules):
    while True:
        print("\n--- " + niveau + " ---")
        for i in range(len(formules)):
            print(str(i + 1) + ". " + formules[i][0])
        print("0. Retour")

        choix = input("Formule : ")

        if choix == "0":
            break

        if choix.isdigit():
            numero = int(choix)

            if 1 <= numero <= len(formules):
                print("\n" + formules[numero - 1][0])
                print(formules[numero - 1][1])
                input("Entree pour continuer")
            else:
                print("Choix invalide")
        else:
            print("Choix invalide")


seconde = [
    ("Identite remarquable", "(a+b)^2 = a^2 + 2ab + b^2"),
    ("Pythagore", "a^2 + b^2 = c^2"),
    ("Coefficient directeur", "m = (yB-yA)/(xB-xA)")
]

premiere = [
    ("Discriminant", "Delta = b^2 - 4ac"),
    ("Solutions", "x = (-b +/- racine(Delta))/(2a)"),
    ("Derivee d'une puissance", "(x^n)' = n*x^(n-1)")
]

terminale = [
    ("Derivee de l'exponentielle", "(e^x)' = e^x"),
    ("Primitive de x^n", "x^(n+1)/(n+1) + C, n != -1"),
    ("Probabilite conditionnelle", "P_A(B) = P(A inter B)/P(A)")
]


while True:
    print("\n=== AK MATHS ===")
    print("1. Seconde")
    print("2. Premiere")
    print("3. Terminale")
    print("0. Quitter")

    choix = input("Ton choix : ")

    if choix == "1":
        afficher_formules("SECONDE", seconde)
    elif choix == "2":
        afficher_formules("PREMIERE", premiere)
    elif choix == "3":
        afficher_formules("TERMINALE", terminale)
    elif choix == "0":
        print("A bientot !")
        break
    else:
        print("Choix invalide")
