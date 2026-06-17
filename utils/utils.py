from random import choice

from bson.objectid import ObjectId
from database.db import db

def select_client():
    clients = list(db.clients.find())

    if not clients:
        print("Aucun client en bdd")
        return None

    print("\n ---Selectionnez un client ----")
    for i, c in enumerate(clients,1):
        print(f"{i}. {c['nom'].upper()} {c['prenom']} | {c['email']}")

    cl_choice = input("\nEntrez le numéro du client (0 pour annuler): ")
    if cl_choice == '0':
        return None

    try:
        index = int(cl_choice) - 1
        if 0 <= index < len(clients):
            return clients[index]['_id']
        else:
            print("Pas de client trouvé pour ce numéro")
            return None
    except ValueError:
        print("Veuillez entrer un nombre valide")
        return None
