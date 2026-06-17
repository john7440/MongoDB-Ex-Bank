from datetime import datetime
from utils import utils

from database.db import db

def deposit():
    print("\n --- Effectuer un dépot---")
    account_id = utils.select_account()

    if account_id == 0:
        return

    try:
        amount = float(input("Montant à déposer : "))
        if amount <= 0:
            print("Le montant doit etre positif!")
            return
    except ValueError:
        print("Montant invalide")
        return

    payment_method = input("Mode de paiement (ex: Especes, Cheque, Croquettes...) : ")

    operation = {
        "typeOperation": "DEPOT",
        "montant": amount,
        "dateOperation": datetime.now(),
        "description": "Dépot au guichet",
        "compteSourceId": account_id,
        "modePaiement": payment_method
    }
    db.operations.insert_one(operation)

    db.comptes.update_one({"_id": account_id},{"$inc": {"solde": amount}},)
    print(f"Dépot de {amount} {payment_method} effectué avec succes")

def withdrawal():
    print("\n --- Effectuer un retrait ---")
    account_id = utils.select_account()
    if account_id == 0:
        return

    account = db.comptes.find_one({"_id": account_id})
    print(f"Solde disponible : {account['solde']} €")

    try:
        amount = float(input("Montant à retirer: "))
        costs = float(input("Frais de retrait (0 si aucun) : ") or "0")

        total_withdrawal = amount + costs
        if total_withdrawal > account['solde']:
            print("Solde insuffisant !")
            return
    except ValueError:
        print("Montant invalide")
        return

    operation = {
        "typeOperation": "RETRAIT",
        "montant": amount,
        "dateOperation": datetime.now(),
        "description": "Retrait d'especes",
        "compteSourceId": account_id,
        "frais": costs
    }
    db.operations.insert_one(operation)

    db.comptes.update_one({"_id": account_id},{"$inc": {"solde": -total_withdrawal}})
    print(f"Retrait de {amount}€ (frais: {costs}€) effectué")

#------------menu operation------------------
def menu_operations():
    while True:
        print("\n=== MENU OPERATIONS ===")
        print("1. Dépot")
        print("2. Retrait")
        print("0. Retour au menu principal")

        operation_choice = input("Votre choix: ")
        match operation_choice:
            case "1":deposit()
            case "2":withdrawal()
            case "0":return
            case _: print("choix invalide !")

