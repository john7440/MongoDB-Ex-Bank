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

def transfer():
    print("\n --- Effectuer un virement ---")
    print("\n[1/2] Sélectionnez le compte SOURCE (celui qui envoie l'argent) :")
    source_account_id = utils.select_account()
    if not source_account_id:
        return

    print("\n[2/2] Sélectionnez le compte DESTINATAIRE (celui qui reçoit l'argent) :")
    receiving_account_id = utils.select_account()
    if not receiving_account_id:
        return

    if receiving_account_id == source_account_id:
        print("Le compte source et destinataire doivent etre différents")
        return

    source_account = db.comptes.find_one({"_id": source_account_id})

    try:
        amount =float(input(f"Montant à virer (Solde dispo: {source_account['solde']} €) : "))
        if amount > source_account['solde']:
            print("Solde insuffisant")
            return
    except ValueError:
        print("Montant invalide")
        return

    motif = input("Motif du virement : ")

    operation = {
        "typeOperation": "VIREMENT",
        "montant": amount,
        "dateOperation": datetime.now(),
        "description": "Virement émis",
        "compteSourceId": source_account_id,
        "compteDestinataireId": receiving_account_id,
        "motif": motif
    }
    db.operations.insert_one(operation)

    db.comptes.update_one({"_id": source_account_id}, {"$inc": {"solde": -amount}})
    db.comptes.update_one({"_id": receiving_account_id}, {"$inc": {"solde": amount}})

    print(f"Virement de {amount} € effectué avec succès")

def transaction_history():
    print("\n ---Historique des operations ---")
    print("De quel compte voulez vous voir l'historique ?")
    account_id = utils.select_account()

    if not account_id:
        return

    operations = db.operations.find({"$or": [{"compteSourceId": account_id},{"compteDestinataireId": account_id}]
                                        }).sort("dateOperation", -1)
    print("\n===== RELEVÉ D'OPERATIONS ====")
    ops_list = list(operations)
    if not ops_list:
        print("Aucune opération pour ce compte")
    else:
        for op in ops_list:
            date_str = op['dateOperation'].strftime('%d/%m/%Y %H:%M')

            if op['typeOperation'] == "DEPOT":
                print(f"[{date_str}] DEPOT   : +{op['montant']} € (Mode de paiement: {op.get('modePaiement', 'N/A')})")

            elif op['typeOperation'] == "RETRAIT":
                print(f"[{date_str}] RETRAIT : -{op['montant']} €  + (Frais: {op.get('frais', 0)}€)")

            elif op['typeOperation'] == "VIREMENT":
                if op['compteSourceId'] == account_id:
                    print(f"[{date_str}]VIREMENT ÉMIS : -{op['montant']} € (Motif: {op.get('motif', '')})")
                else:
                    print(f"[{date_str}]VIREMENT REÇU : +{op['montant']} € (Motif: {op.get('motif', '')})")
    print("===============================")

#------------menu operation------------------
def menu_operations():
    while True:
        print("\n=== MENU OPERATIONS ===")
        print("1. Dépot")
        print("2. Retrait")
        print("3. Virement")
        print("4. Historique des opérations")
        print("0. Retour au menu principal")

        operation_choice = input("Votre choix: ")
        match operation_choice:
            case "1":deposit()
            case "2":withdrawal()
            case "3":transfer()
            case "4":transaction_history()
            case "0":return
            case _: print("choix invalide !")

