
from math import pi

def convertir():
    print("=== CONVERTISSEUR AK ===")
    print("1. Longueurs")
    print("2. Masses")
    print("3. Vitesses")
    print("4. Temperatures")
    print("5. Angles")

    choix = input("Categorie : ")

    if choix == "1":
        unites = ["m", "km", "cm", "mm"]
        facteurs = [1, 1000, 0.01, 0.001]

    elif choix == "2":
        unites = ["kg", "g", "mg"]
        facteurs = [1, 0.001, 0.000001]

    elif choix == "3":
        unites = ["m/s", "km/h"]
        facteurs = [1, 1 / 3.6]

    elif choix == "4":
        print("1. Celsius vers Fahrenheit")
        print("2. Fahrenheit vers Celsius")
        temp = input("Choix : ")
        valeur = float(input("Temperature : "))

        if temp == "1":
            resultat = valeur * 9 / 5 + 32
            print(resultat, "F")
        elif temp == "2":
            resultat = (valeur - 32) * 5 / 9
            print(resultat, "C")
        else:
            print("Choix invalide")
        return

    elif choix == "5":
        print("1. Degres vers radians")
        print("2. Radians vers degres")
        angle = input("Choix : ")
        valeur = float(input("Angle : "))

        if angle == "1":
            resultat = valeur * pi / 180
            print(resultat, "rad")
        elif angle == "2":
            resultat = valeur * 180 / pi
            print(resultat, "degres")
        else:
            print("Choix invalide")
        return

    else:
        print("Categorie invalide")
        return

    print("Unites disponibles :")
    for i in range(len(unites)):
        print(i + 1, "-", unites[i])

    depart = int(input("Unite de depart : ")) - 1
    arrivee = int(input("Unite d'arrivee : ")) - 1

    if depart < 0 or depart >= len(unites):
        print("Unite invalide")
        return

    if arrivee < 0 or arrivee >= len(unites):
        print("Unite invalide")
        return

    valeur = float(input("Valeur a convertir : "))

    resultat = valeur * facteurs[depart] / facteurs[arrivee]

    print("Resultat :")
    print(resultat, unites[arrivee])


convertir()
