
contacts = []


def ajouter_contact():
    nom = input("Nom du contact : ").strip()

    if nom == "":
        print("Erreur : le nom est obligatoire.")
        return

    telephone = input("Telephone : ").strip()

    if telephone == "":
        print("Erreur : le telephone est obligatoire.")
        return

    email = input("Email : ").strip()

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
        return

    print("\n===== LISTE DES CONTACTS =====")

    for contact in contacts:
        print("----------------------------")
        print("Nom :", contact["nom"])
        print("Telephone :", contact["telephone"])
        print("Email :", contact["email"])

    print("----------------------------")


def rechercher_contact():
    nom_recherche = input("Nom a rechercher : ").strip().lower()

    for contact in contacts:
        if contact["nom"].lower() == nom_recherche:
            print("Contact trouve :")
            print("Nom :", contact["nom"])
            print("Telephone :", contact["telephone"])
            print("Email :", contact["email"])
            return

    print("Contact introuvable.")


def supprimer_contact():
    nom_supprimer = input("Nom du contact a supprimer : ").strip().lower()

    for contact in contacts:
        if contact["nom"].lower() == nom_supprimer:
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
