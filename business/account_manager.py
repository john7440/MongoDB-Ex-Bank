from datetime import datetime

from database.db import db
from utils import utils

def create_account():
    print("\n --- Création d'un compte ---")
    print("A quel client appartient ce compte ?")
    client_id = utils.select_client()

    if not client_id:
        print("Création annulée : aucun client selectionné")
        return

    account_number = input("N° compte (ex: FR123456789): ")
    try:
        balance = float(input("Solde initial: "))
    except ValueError:
        print("Montant invalide ! solde mis a 0.0")
        balance = 0.0

    new_account = {"numeroCompte": account_number, "solde": balance, 'dateCreation': datetime.now(),
                   "statut": "'ACTIF", "clientId": client_id}

    db.comptes.insert_one(new_account)
    print("Compte créé avec succes")

def display_accounts():
    print("\n --- Liste des comptes ---")
    comptes = list(db.comptes.find())

    if not comptes:
        print("Comptes non existant")
        return
    for c in comptes:
        print(f"{c['numeroCompte']} | {c['solde']} | {c['statut']}")



