def force(password):
    score = 0

    minuscule = False
    majuscule = False
    chiffre = False
    special = False

    for lettre in password:
        if lettre.islower():
            minuscule = True
        elif lettre.isupper():
            majuscule = True
        elif lettre.isdigit():
            chiffre = True
        elif not lettre.isalnum():
            special = True

    if minuscule:
        score += 1
    if majuscule:
        score += 1
    if chiffre:
        score += 1
    if special:
        score += 1
    if len(password) > 8:
        score += 1

    return score


def analyse(password):
    score = force(password)

    if score <= 2:
        niveau = "mauvais"
    elif score <= 4:
        niveau = "moyen"
    else:
        niveau = "fort"

    print("la force du mots de passe est ", niveau)
    print("score: ", score, "/ 5")

    print("critere non respecter: ")

    if not any(c.islower() for c in password): # sa check si il y a pas de minuscule dans le password
        print("-pas de minuscule")
    if not any(c.isupper() for c in password):
        print("-pas de majuscule ")
    if not any(c.isdigit() for c in password):
        print("-pas de nombre")
    if not any(not c.isalnum() for c in password):
        print("-pas de charactere special")
    if len(password) <= 8:
        print("-le mots de passe doit avoir au moins 8 charactere")



while True:
    password = input("entre votre mots de passe: ")

    if password == "":
        print("le mots de passe ne peux pas etre vide")
    else:
        analyse(password)

    continuer = input("voulez vous tester avec un autre mots de passe? : ")

    if continuer != "oui":
        break

