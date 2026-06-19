from database.db import db
from utils import utils
from models.client_model import Client

#------------------------create--------------------------
def create_client():
    print("\n--- Création d'un client -----")
    nom = input("Nom: ")
    prenom = input("Prenom: ")
    email = input("Email: ")
    adresse = input("Adresse: ")

    new_client = Client(nom, prenom, email, adresse)
    db.clients.insert_one(new_client.to_dict())
    print(f"Client {new_client.nom} {new_client.prenom} créé !")

#---------------------------read all -------------------------------
def display_clients():
    print("\n --- Liste des clients --- ")
    documents = db.clients.find()

    clients = [Client.from_dict(doc) for doc in documents]
    if not clients:
        print("Aucun client trouvé")
        return
    for c in clients:
        print(f"{c.nom.upper()} {c.prenom} | {c.email} | {c.adresse}")

#------------------- search -----------------------------------------
def search_client():
    print("\n --Rechercher un client --- ")
    client_name = input("Nom du client (complet ou partiel): ")
    documents = list(db.clients.find({"nom": {"$regex": client_name, "$options": "i"}}))

    clients = [Client.from_dict(doc) for doc in documents]

    if not clients:
        print('Aucun client avec ce nom trouvé')
    else:
        for c in clients:
            print(f"{c.nom.upper()} {c.prenom} | {c.adresse}")

#---------------------------update----------------------------------
def update_client():
    print("\n -- Modification d'un client --- ")
    client_id = utils.select_client()

    if not client_id:
        print("client introuvable !")
        return

    doc = db.clients.find_one({"_id": client_id})
    client = Client.from_dict(doc)

    client.nom = input(f"Nouveau nom ({client.nom}) : ") or client.nom
    client.prenom = input(f"Nouveau prénom ({client.prenom}) : ") or client.prenom
    client.email = input(f"Nouvel email ({client.email}) : ") or client.email
    client.adresse = input(f"Nouvelle adresse ({client.adresse}) : ") or client.adresse

    db.clients.update_one(
        {"_id": client_id},{"$set": {"nom": client.nom,"prenom": client.prenom,"email": client.email,
            "adresse": client.adresse}}
    )
    print("Client mis à jour avec succès")

#--------------------------delete------------------------------------
def delete_client():
    print("\n -- Supprimer un client --- ")
    client_id = utils.select_client()

    if not client_id:
        print("client introuvable !")
        return

    comptes_count = db.comptes.count_documents({"client_id": client_id})
    if comptes_count > 0:
        print("Impossible : ce client possède encore au moins 1 compte actif!")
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
