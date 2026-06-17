from database.db import db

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