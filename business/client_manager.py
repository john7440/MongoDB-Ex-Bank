from database.db import db
from bson.objectid import ObjectId

def create_client():
    print("\n--- Création d'un client -----")
    nom = input("Nom: ")
    prenom = input("Prenom: ")
    email = input("Email: ")
    adresse = input("Adresse: ")

    new_client = { "nom": nom,"prenom": prenom, "email": email, "adresse": adresse}
    resultat = db.clients.insert_one(new_client)
    print(f"Client {resultat.nom} {resultat.prenom} créé !")

def display_clients():
    print("\n --- Liste des clients --- ")
    clients = list(db.clients.find())
    if not clients:
        print("Aucun client trouvé")
        return
    for client in clients:
        print(f"'{client['id']} {client['nom'].upper()} {client['prenom']} :  {client['email']}")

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
    search_id = input("ID: ")
    try:
        client_id = ObjectId(search_id)
        client = db.clients.find_one({"_id": client_id})

        if not client:
            print("client introuvable !")
            return

        new_name = input(f"Nouveau nom ({client['nom']}) : ") or client['nom']
        new_fname = input(f"Nouveau prénom ({client['prenom']}) : ") or client['prenom']
        new_email = input(f"Nouvel email ({client['email']}) : ") or client['email']
        new_address = input(f"Nouvelle adresse ({client['adresse']}) : ") or client['adresse']

        db.clients.update_one({"_id": client_id},
            {"$set": {"nom": new_name, "prenom": new_fname, "email": new_email, "adresse": new_address}}
        )

    except Exception as e:
        print("Id invalive: ", e)

def delete_client():
    print("\n -- Supprimer un client --- ")
    search_id = input("ID: ")
    try:
        client_id = db.clients.find_one({"_id": ObjectId(search_id)})
        result = db.clients.delete_one({"_id": ObjectId(client_id)})
        if result.deleted_count > 0:
            print("Client correctement supprimé")
        else:
            print("Client introuvable !")
    except Exception as e:
        print("Id invalide: ", e)