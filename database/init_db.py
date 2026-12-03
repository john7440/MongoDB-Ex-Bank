"""Insert demo records into a disposable, empty bank database."""

from bson import ObjectId
from pymongo import MongoClient

from models.account_model import Account
from models.client_model import Client
from models.operation_model import Deposit, Transfer, Withdrawal


def _demo_id(sequence: int) -> ObjectId:
    """Assign stable IDs so concurrent seed attempts cannot duplicate fixtures."""
    return ObjectId(f"ba4bd3000000000000{sequence:06x}")


def seed_demo_data(db) -> bool:
    """Insert a complete fixture into empty banking collections only.

    Return False if any banking collection has data. A failed insert may leave
    a partial fixture on a standalone server; the next attempt skips it. This
    routine never deletes or updates records to repair partial data.
    """
    collections = (db.clients, db.comptes, db.operations)
    if any(collection.find_one({}, {"_id": 1}) is not None for collection in collections):
        return False

    clients = [
        Client(nom="Moreau", prenom="Camille", email="camille@example.invalid",
               adresse="Adresse de démonstration A", _id=_demo_id(1)),
        Client(nom="Martin", prenom="Théo", email="theo@example.invalid",
               adresse="Adresse de démonstration B", _id=_demo_id(2)),
        Client(nom="Bernard", prenom="Éva", email="eva@example.invalid",
               adresse="Adresse de démonstration C", _id=_demo_id(3)),
    ]
    first, second, third = accounts = [
        Account(numero_compte="FR123456789", solde=1_500_000.00, statut="ACTIF",
                client_id=clients[0]._id, _id=_demo_id(11)),
        Account(numero_compte="FR987654321", solde=9.00, statut="ACTIF",
                client_id=clients[1]._id, _id=_demo_id(12)),
        Account(numero_compte="FR666666666", solde=8_300_000.26, statut="ACTIF",
                client_id=clients[2]._id, _id=_demo_id(13)),
    ]
    cash = Deposit(montant=5900, description="Dépôt de salaire", compte_source_id=first._id,
                   mode_paiement="Espèces", _id=_demo_id(21))
    bonus = Deposit(montant=57, description="Dépôt complémentaire", compte_source_id=second._id,
                    mode_paiement="Espèces", _id=_demo_id(22))
    withdrawal = Withdrawal(montant=50, description="Retrait au distributeur",
                            compte_source_id=second._id, frais=1.50, _id=_demo_id(23))
    transfer = Transfer(montant=850.50, description="Remboursement",
                        compte_source_id=third._id, compte_destinataire_id=first._id,
                        motif="Dépense partagée", _id=_demo_id(24))

    first.solde += cash.montant + transfer.montant
    second.solde += bonus.montant - withdrawal.montant - withdrawal.frais
    third.solde -= transfer.montant

    db.clients.insert_many([client.to_dict() for client in clients])
    db.comptes.insert_many([account.to_dict() for account in accounts])
    db.operations.insert_many([op.to_dict() for op in (cash, bonus, withdrawal, transfer)])
    return True


def main():
    """Run the opt-in seed from the command line."""
    with MongoClient("localhost", 27017) as client:
        if seed_demo_data(client["bank_db"]):
            print("Données de démonstration ajoutées.")
        else:
            print("Initialisation ignorée : la base contient déjà des données.")


if __name__ == "__main__":
    main()
