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

def show_account():
    print('\n --- Consulter un compte ----')
    compte_id = utils.select_account()

    if not compte_id:
        print("Comptes non existant")
        return

    account = db.comptes.find_one({'_id': compte_id})
    client = db.clients.find_one({'_id': account['clientId']})

    print("\n=== DETAILS DU COMPTE ===")
    print(f"Numéro : {account['numeroCompte']}")
    print(f"Solde: {account['solde']} €")
    print(f"Statut: {account['statut']}")
    print(f"Créé le : {account['dateCreation'].strftime('%d/%m/%Y %H:%M')}")
    if client:
        print(f"Propriétaire : {client['nom']} {client['prenom']}")
    print("=========================")

def update_account_status():
    compte_id = utils.select_account()

    if not compte_id:
        print("Comptes non existant")
        return

    account = db.comptes.find_one({'_id': compte_id})

    print(f"Statut actuel : {account['statut']}")
    print("Nouveaux statuts possibles : 1. ACTIF | 2. SUSPENDU | 3. CLOTURE")
    status_choice = input("Votre choix (laisser vide pour ne rien changer) : ")

    new_status = account['statut']
    if status_choice == "1": new_status = "ACTIF"
    elif status_choice == "2": new_status = "SUSPENDU"
    elif status_choice == "3": new_status = "CLOTURE"

    db.comptes.update_one({"_id": compte_id},{"$set": {"statut": new_status}}
    )
    print("Statut du compte mis à jour")

def delete_account():
    compte_id = utils.select_account()

    if not compte_id:
        return

    db.comptes.delete_one({'_id': compte_id})
    print("Compte supprimé avec succes")


#------------menu account------------------
def menu_accounts():
    while True:
        print("\n=== MENU COMPTES ===")
        print("1. Créer un compte")
        print("2. Liste des comptes")
        print("3. Consulter un compte")
        print("4. Modifier un compte")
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

