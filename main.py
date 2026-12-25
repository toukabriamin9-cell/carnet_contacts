contacts = []


def ajouter_contact():
    nom = input("Donner le nom : ")
    telephone = input("Donner le numero de telephone : ")
    email = input("Donner l'adresse email : ")

    contact = {
        "nom": nom,
        "telephone": telephone,
        "email": email
    }

    contacts.append(contact)

    print("Contact ajoute avec succes !")


def afficher_contacts():
    if len(contacts) == 0:
        print("Aucun contact disponible.")
    else:
        print("\n===== LISTE DES CONTACTS =====")

        for contact in contacts:
            print("Nom :", contact["nom"])
            print("Telephone :", contact["telephone"])
            print("Email :", contact["email"])
            print("--------------------------")


def rechercher_contact():
    nom_recherche = input("Donner le nom du contact a rechercher : ")

    trouve = False

    for contact in contacts:
        if contact["nom"].lower() == nom_recherche.lower():
            print("Contact trouve :")
            print("Nom :", contact["nom"])
            print("Telephone :", contact["telephone"])
            print("Email :", contact["email"])
            trouve = True

    if trouve == False:
        print("Contact introuvable.")


def rechercher_contact():
    nom_recherche = input("Donner le nom du contact a rechercher : ")
    trouve = False

    for contact in contacts:
        if contact["nom"].lower() == nom_recherche.lower():
            print("Contact trouve :")
            print("Nom :", contact["nom"])
            print("Telephone :", contact["telephone"])
            print("Email :", contact["email"])
            trouve = True

    if trouve == False:
        print("Contact introuvable.")


def supprimer_contact():
    nom_suppression = input("Donner le nom du contact a supprimer : ")

    for contact in contacts:
        if contact["nom"].lower() == nom_suppression.lower():
            contacts.remove(contact)
            print("Contact supprime avec succes !")
            return

    print("Contact introuvable.")


def supprimer_contact():
    nom_suppression = input("Donner le nom du contact a supprimer : ")

    for contact in contacts:
        if contact["nom"].lower() == nom_suppression.lower():
            contacts.remove(contact)
            print("Contact supprime avec succes !")
            return

    print("Contact introuvable.")


def afficher_menu():
    print("\n===== CARNET DE CONTACTS =====")
    print("1. Ajouter un contact")
    print("2. Afficher les contacts")
    print("3. Rechercher un contact")
    print("4. Supprimer un contact")
    print("0. Quitter")


def menu():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_contact()

        elif choix == "2":
            afficher_contacts()

        elif choix == "3":
            rechercher_contact()

        elif choix == "4":
            supprimer_contact()

        elif choix == "0":
            print("Au revoir !")
            break

        else:
            print("Choix invalide !")


if __name__ == "__main__":
    menu()
