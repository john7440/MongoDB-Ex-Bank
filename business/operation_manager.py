from datetime import datetime
from utils import utils

from database.db import db

def deposit():
    print("\n --- Effectuer un dépot---")
    compte_id = utils.select_account()

    if compte_id == 0:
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
        "compteSourceId": compte_id,
        "modePaiement": payment_method
    }
    db.operations.insert_one(operation)

    db.comptes.update_one({"_id": compte_id},{"$inc": {"solde": amount}},)
    print(f"Dépot de {amount} {payment_method} effectué avec succes")

#------------menu operation------------------
def menu_operations():
    while True:
        print("\n=== MENU OPERATIONS ===")
        print("1. Dépot")
        print("0. Retour au menu principal")

        operation_choice = input("Votre choix: ")
        match operation_choice:
            case "1":deposit()
            case "0":return
            case _: print("choix invalide !")

