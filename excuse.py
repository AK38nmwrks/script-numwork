
import random

excuses = [
    # Devoirs oublies
    "Mon chien a mange mon devoir.",
    "Mon stylo etait en greve.",
    "J'ai oublie que j'etais eleve.",
    "Mon cerveau etait en mise a jour.",
    "La feuille a disparu mysterieusement.",
    "J'ai confondu devoir et vacances.",
    "Mon cahier est reste en mode avion.",
    "J'ai fait le devoir dans ma tete.",
    "J'ai range mon devoir tellement bien que je l'ai perdu.",
    "Mon imprimante a refuse de cooperer.",

    # Controles et revisions
    "J'ai revise le mauvais chapitre.",
    "Mon cerveau a oublie le mot de passe.",
    "J'ai appris la lecon de l'annee prochaine.",
    "Je connaissais la reponse, mais elle ne voulait pas sortir.",
    "Mon cerveau a plante au mauvais moment.",
    "J'ai confondu le controle avec un entrainement.",
    "J'ai revise, mais pas la bonne matiere.",
    "Ma memoire etait en vacances.",
    "J'ai oublie tout ce que je savais en entrant.",
    "La lecon etait trop bien cachee dans mon cahier.",

    # Retards
    "Mon reveil a fait une sieste.",
    "Le temps est passe trop vite.",
    "J'ai suivi le mauvais couloir.",
    "Mes chaussures n'etaient pas pretes.",
    "J'ai attendu le bus qui n'existait pas.",
    "J'ai perdu cinq minutes en cherchant mes cinq minutes.",
    "Mon sac etait plus lent que moi.",
    "J'ai pris le chemin le plus long sans le vouloir.",
    "Mon reveil etait en greve lui aussi.",
    "Je suis arrive a l'heure... dans une autre dimension.",

    # Excuses absurdes
    "Un pigeon m'a regarde bizarrement.",
    "Mon chat a cache mon emploi du temps.",
    "La lune m'a deconcentre.",
    "Mon frigo faisait un bruit suspect.",
    "J'ai du sauver une mouche en danger.",
    "Un extraterrestre m'a demande mon chemin.",
    "Mon oreiller m'a retenu en otage.",
    "J'ai perdu un duel contre ma couette.",
    "Mon stylo a tente de s'enfuir.",
    "J'ai ete distrait par un nuage.",
    "Mon bureau etait trop confortable.",
    "J'ai cherche la motivation sous mon lit.",
    "Mon cerveau a redemarre tout seul.",
    "J'ai parle a mon cahier, il n'a pas repondu.",
    "J'ai ete choisi pour une mission secrete.",
    "Mon hamster imaginaire avait besoin d'aide.",
    "J'ai attendu que mon devoir se fasse tout seul.",
    "Mon cartable a fait une greve surprise.",
    "J'ai confondu mardi et le jour de la flemme.",
    "J'ai voulu travailler, mais mon canapé m'a appele.",

    # Excuses originales
    "J'ai tellement voulu bien faire que j'ai oublie de commencer.",
    "J'ai perdu la notion du temps en rangeant.",
    "J'ai commence par la fin et je me suis perdu.",
    "J'ai fait une pause avant meme de commencer.",
    "J'ai cherche mon cahier alors qu'il etait dans mon sac.",
    "J'ai oublie de noter le devoir.",
    "J'ai cru que c'etait facultatif.",
    "J'ai pris une feuille, mais pas la bonne.",
    "J'ai fait le devoir, mais je l'ai laisse a la maison.",
    "J'ai eu une panne de concentration.",
]

print("GENERATEUR D'EXCUSES")
print("--------------------")
print(random.choice(excuses))
