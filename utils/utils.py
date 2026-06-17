from database.db import db
from models.client_model import Client
from models.account_model import Account
from models.operation_model import Deposit, Withdrawal, Transfer


#--------------------------------clients---------------------------------------
def select_client():
    documents = db.clients.find()
    clients = [Client.from_dict(doc) for doc in documents]

    if not clients:
        print("Aucun client en bdd")
        return None

    print("\n ---Selectionnez un client ----")
    for i, c in enumerate(clients,1):
        print(f"{i}. {c.nom.upper()} {c.prenom} | {c.email}")

    cl_choice = input("\nEntrez le numéro du client (0 pour annuler): ")
    if cl_choice == '0':
        return None

    try:
        index = int(cl_choice) - 1
        if 0 <= index < len(clients):
            return clients[index]._id
        else:
            print("Pas de client trouvé pour ce numéro")
            return None
    except ValueError:
        print("Veuillez entrer un nombre valide")
        return None

#  -------------------------------comptes -------------------------------------
def select_account():
    documents = db.comptes.find()
    accounts = [Account.from_dict(doc) for doc in documents]

    if not accounts:
        print("Pas de compte en bdd")
        return None

    print("\n ---Selectionnez un compte ----")
    for i, c in enumerate(accounts,1):
        client_doc = db.clients.find_one({"_id": c.client_id})
        client = Client.from_dict(client_doc) if client_doc else None
        nom_client = f"{client.nom} {client.prenom}" if client else "Client Inconnu"

        print(f"{i}. {c.numero_compte} | Solde: {c.solde}€ | Statut: {c.statut} | Propriétaire: {nom_client}")

    account_choice = input("\nEntrez le n° du compte (0 pour annuler): ")
    if account_choice == '0':
        return None
    try:
        index = int(account_choice) - 1
        if 0 <= index < len(accounts):
            return accounts[index]._id
        else:
            print("Numéro hors limite")
            return None
    except ValueError:
        print("Veuillez entrer un nombre valide")
        return None

def polymorphisme_from_doc(doc):
    """prend un doc Mongo et retourne le bon objet enfant"""
    if doc['type_operation'] == "DEPOT":
        return Deposit(doc['montant'], doc['description'], doc['compte_source_id'], doc.get('mode_paiement'), doc['date_operation'], doc['_id'])
    elif doc['type_operation'] == "RETRAIT":
        return Withdrawal(doc['montant'], doc['description'], doc['compte_source_id'], doc.get('frais'), doc['date_operation'], doc['_id'])
    elif doc['type_operation'] == "VIREMENT":
        return Transfer(doc['montant'], doc['description'], doc['compte_source_id'], doc.get('compte_destinataire_id'), doc.get('motif'), doc['date_operation'], doc['_id'])
    return None