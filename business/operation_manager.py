from models.account_model import Account
from models.operation_model import Deposit, Withdrawal, Transfer
from utils import utils

from database.db import db

def get_active_account(account_id):
    doc = db.accounts.find_one({"_id": account_id})
    account = Account.from_dict(doc)
    if not account:
        print("Compte introuvale")
        return None
    if account.statut != "ACTIF":
        print(f"Operation annulée: le compte est {account.statut}")
        return None
    return account

#-----------------Depot-----------------------
def deposit():
    print("\n --- Effectuer un dépot---")
    account_id = utils.select_account()

    account = get_active_account(account_id)
    if not account:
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

    new_deposit = Deposit(
        montant=amount,
        description="Dépot au guichet",
        compte_source_id=account_id,
        mode_paiement=payment_method
    )
    db.operations.insert_one(new_deposit.to_dict())

    db.comptes.update_one({"_id": account_id}, {"$inc": {"solde": amount}})
    print(f"Dépot de {amount} ({payment_method}) effectué avec succes")

#-------------------------------retrait-----------------
def withdrawal():
    print("\n --- Effectuer un retrait ---")
    account_id = utils.select_account()

    account = get_active_account(account_id)
    if not account:
        return

    print(f"Solde disponible : {account.solde} €")

    try:
        amount = float(input("Montant à retirer : "))
        costs = float(input("Frais de retrait (0 si aucun) : ") or "0")
        if amount <= 0:
            print("Le montant doit être positif !")
            return
    except ValueError:
        print("Montant invalide")
        return

    if (amount + costs) > account.solde:
        print(f"Solde insuffisant! (Requis : {amount + costs:,.2f} € | Disponible : {account.solde:,.2f} €)")
        return

    new_withdrawal = Withdrawal(
        montant=amount,
        description="Retrait d'espèces",
        compte_source_id= account_id,
        frais=costs
    )

    db.operations.insert_one(new_withdrawal.to_dict())
    db.comptes.update_one({"_id": account_id}, {"$inc": {"solde": -(amount + costs)}})
    print(f"Retrait de {amount} € ( + frais: {costs} €) effectué")

#-----------------------virement--------------------------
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

    source_account_doc = db.comptes.find_one({"_id": source_account_id})
    source_account = Account.from_dict(source_account_doc)

    try:
        amount =float(input(f"Montant à virer (Solde dispo: {source_account.solde} €) : "))
        if amount > source_account.solde:
            print("Solde insuffisant")
            return
    except ValueError:
        print("Montant invalide")
        return

    motif = input("Motif du virement : ")

    new_transfer = Transfer(
        montant=amount,
        description="Virement émis",
        compte_source_id=source_account_id,
        compte_destinataire_id=receiving_account_id,
        motif=motif
    )
    db.operations.insert_one(new_transfer.to_dict())

    db.comptes.update_one({"_id": source_account_id}, {"$inc": {"solde": -amount}})
    db.comptes.update_one({"_id": receiving_account_id}, {"$inc": {"solde": amount}})

    print(f"Virement de {amount} € effectué avec succès")

#-------------------historique-----------------------------------
def transaction_history():
    print("\n ---Historique des operations ---")
    print("De quel compte voulez vous voir l'historique ?")
    account_id = utils.select_account()

    if not account_id:
        return

    documents = (db.operations.find({"$or": [{"compte_source_id": account_id}, {"compte_destinataire_id": account_id}]})
                 .sort("date_operation", -1))

    operations = [utils.polymorphisme_from_doc(doc) for doc in documents]

    print("\n============ RELEVÉ D'OPERATIONS ================")
    if not operations:
        print("Aucune opération pour ce compte")
    else:
        for op in operations:
            date_str = op.date_operation.strftime('%d/%m/%Y %H:%M')

            if isinstance(op, Deposit):
                print(f"[{date_str}] DEPOT   : +{op.montant} € (Mode: {op.mode_paiement})")
            elif isinstance(op, Withdrawal):
                print(f"[{date_str}] RETRAIT : -{op.montant} € (Frais: {op.frais}€)")
            elif isinstance(op, Transfer):
                if op.compte_source_id == account_id:
                    print(f"[{date_str}] VIREMENT EMIS : -{op.montant} € (Motif: {op.motif})")
                else:
                    print(f"[{date_str}] VIREMENT REÇU : +{op.montant} € (Motif: {op.motif})")
            print("=============================================")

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

