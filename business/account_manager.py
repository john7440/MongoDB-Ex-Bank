from database.db import db
from models.account_model import Account
from models.client_model import Client
from utils import utils

#--------------------------create----------------------------------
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

    new_account = Account(numero_compte= account_number, solde=balance, statut="ACTIF", client_id=client_id)

    db.comptes.insert_one(new_account.to_dict())
    print("Compte créé avec succes")

#--------------------------read all----------------------------------
def display_accounts():
    print("\n --- Liste des comptes ---")
    documents = db.comptes.find()
    accounts = [Account.from_dict(doc) for doc in documents]

    if not accounts:
        print("Comptes non existant")
        return
    for c in accounts:
        print(f"Numéro: {c.numero_compte} | Solde: {c.solde} € | Statut: {c.statut}")

def show_account():
    print('\n --- Consulter un compte ----')
    compte_id = utils.select_account()

    if not compte_id:
        print("Compte non existant")
        return

    doc = db.comptes.find_one({"_id": compte_id})
    account = Account.from_dict(doc)

    client_doc = db.clients.find_one({"_id": account.client_id})
    client = Client.from_dict(client_doc)

    print("\n=== DETAILS DU COMPTE ===")
    print(f"Numéro : {account.numero_compte}")
    print(f"Solde: {account.solde} €")
    print(f"Statut: {account.statut}")
    print(f"Créé le : {account.date_creation.strftime('%d/%m/%Y %H:%M')}")
    if client:
        print(f"Propriétaire : {client.nom} {client.prenom}")
    print("=========================")

#-----------------------------update------------------------
def update_account_status():
    account_id = utils.select_account()

    if not account_id:
        print("Compte non existant")
        return

    doc = db.comptes.find_one({"_id": account_id})
    account = Account.from_dict(doc)

    print(f"Statut actuel : {account.statut}")
    print("Nouveaux statuts possibles : 1. ACTIF | 2. SUSPENDU | 3. CLOTURE")
    status_choice = input("Votre choix (laisser vide pour ne rien changer) : ")

    new_status = account.statut
    if status_choice == "1": new_status = "ACTIF"
    elif status_choice == "2": new_status = "SUSPENDU"
    elif status_choice == "3": new_status = "CLOTURE"

    account.statut = new_status
    db.comptes.update_one({"_id": account_id}, {"$set": {"statut": account.statut}})
    print("Statut du compte mis à jour")

#-------------------------------delete ----------
def delete_account():
    account_id = utils.select_account()
    if not account_id:
        return

    doc = db.comptes.find_one({"_id": account_id})
    account = Account.from_dict(doc)
    if not account:
        print("Compte introuvable")
        return

    if account.solde != 0:
        print("Impossible de supprimer ce compte (solde positif)")
        return

    db.comptes.delete_one({"_id": account_id})
    print("Compte supprimé avec succes")

#------------menu account------------------
def menu_accounts():
    while True:
        print("\n=== MENU COMPTES ===")
        print("1. Créer un compte")
        print("2. Liste des comptes")
        print("3. Consulter un compte")
        print("4. Modifier statut compte")
        print("5. Supprimer un compte")
        print("0. Retour au menu principal")

        choice = input("Votre choix: ")
        match choice:
            case "1":create_account()
            case "2":display_accounts()
            case "3":show_account()
            case "4":update_account_status()
            case "5":delete_account()
            case "0":return
            case _: print("choix invalide !")

