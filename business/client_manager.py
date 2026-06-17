from database.db import db
from bson.objectid import ObjectId
from utils import utils

def create_client():
    print("\n--- Création d'un client -----")
    nom = input("Nom: ")
    prenom = input("Prenom: ")
    email = input("Email: ")
    adresse = input("Adresse: ")

    new_client = { "nom": nom,"prenom": prenom, "email": email, "adresse": adresse}
    resultat = db.clients.insert_one(new_client)
    print(f"Client {resultat.inserted_id} créé !")

def display_clients():
    print("\n --- Liste des clients --- ")
    clients = list(db.clients.find())
    if not clients:
        print("Aucun client trouvé")
        return
    for client in clients:
        print(f"{client['nom'].upper()} {client['prenom']} :  {client['email']}")

def search_client():
    print("\n --Rechercher un client --- ")
    client_name = input("Nom du client (complet ou partiel: ")
    clients = list(db.clients.find({"nom": {"$regex": client_name, "$options": "i"}}))

    if not clients:
        print('Aucun client avec ce nom trouvé')
    else:
        for client in clients:
            print(f" {client['nom'].upper()} {client['prenom']} : {client['email']}")

def update_client():
    print("\n -- Modification d'un client --- ")
    client_id = utils.select_client()

    if not client_id:
        print("client introuvable !")
        return

    client = db.clients.find_one({"_id": client_id})

    new_name = input(f"Nouveau nom ({client['nom']}) : ") or client['nom']
    new_fname = input(f"Nouveau prénom ({client['prenom']}) : ") or client['prenom']
    new_email = input(f"Nouvel email ({client['email']}) : ") or client['email']
    new_address = input(f"Nouvelle adresse ({client['adresse']}) : ") or client['adresse']

    db.clients.update_one({"_id": client_id},
            {"$set": {"nom": new_name, "prenom": new_fname, "email": new_email, "adresse": new_address}})
    print("Client mis à jour avec succès")

def delete_client():
    print("\n -- Supprimer un client --- ")
    client_id = utils.select_client()

    if not client_id:
        print("client introuvable !")
        return
    db.clients.delete_one({"_id": client_id})
    print("Client supprimé avec success")

#------------menu client------------------
def menu_clients():
    while True:
        print("\n=== MENU CLIENTS ===")
        print("1. Créer un client")
        print("2. Lister les clients")
        print("3. Rechercher un client")
        print("4. Modifier un client")
        print("5. Supprimer un client")
        print("0. Retour au menu principal")

        choice = input("Votre choix: ")
        match choice:
            case "1":create_client()
            case "2":display_clients()
            case "3":search_client()
            case "4":update_client()
            case "5":delete_client()
            case "0":return
            case _: print("choix invalide !")
