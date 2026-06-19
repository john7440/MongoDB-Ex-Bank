from pymongo import MongoClient

from models.account_model import Account
from models.client_model import Client
from models.operation_model import Deposit, Withdrawal, Transfer

client = MongoClient('localhost', 27017)
db = client['bank_db']

#-----réinit---------
db.clients.drop()
db.comptes.drop()
db.operations.drop()

# --------création des clients --------------------
mor = Client(nom="Miop",prenom="Dor",email="dor.miop@skyblog.fr",adresse="3 rue de la pierre en bois")
theo = Client(nom="Sarhane", prenom="Théodore",email="theodort_du_64@3dx.fr", adresse="Salle Connexion")
eva = Client(nom="Zion-Fiscal", prenom="Eva",email="eva_zion_fiscal@impots.gouv", adresse="Panama")

clients_insert = db.clients.insert_many([mor.to_dict(), theo.to_dict(), eva.to_dict()])
mor._id  = clients_insert.inserted_ids[0]
theo._id = clients_insert.inserted_ids[1]
eva._id  = clients_insert.inserted_ids[2]

# ---------------------création comptes------------
compte_mor = Account(numero_compte="FR123456789",solde=1_500_000.00, statut="ACTIF", client_id=mor._id)
compte_theo= Account(numero_compte="FR987654321", solde=9.00,statut="ACTIF",client_id=theo._id)
compte_eva= Account(numero_compte="FR666666666", solde=8_300_000.26, statut="ACTIF", client_id=eva._id)

comptes_insert = db.comptes.insert_many([compte_mor.to_dict(),compte_theo.to_dict(),compte_eva.to_dict()])

compte_mor._id  = comptes_insert.inserted_ids[0]
compte_theo._id = comptes_insert.inserted_ids[1]
compte_eva._id  = comptes_insert.inserted_ids[2]

#-------------operations------------
operations = [
    Deposit(montant=5900, description="Dépot salaire en especes",compte_source_id=compte_mor._id,mode_paiement="Especes"),
    Deposit(montant=57,description="Dépot salaire en croquettes",compte_source_id=compte_theo._id,mode_paiement="Croquettes"),

    Withdrawal(montant=50,description="Retrait distributeur (de croquettes)",compte_source_id=compte_theo._id,frais=1.50),

    Transfer(montant=850.50,description="Remboursement resto",compte_source_id=compte_eva._id,compte_destinataire_id=compte_mor._id,
        motif="Dîner célébration de mardi"),
]

def apply_operation(operation, comptes: dict):
    source = comptes.get(str(operation.compte_source_id))

    if operation.type_operation == "DEPOT":
        source.solde += operation.montant
    elif operation.type_operation == "RETRAIT":
        source.solde -= (operation.montant + operation.frais)
    elif operation.type_operation == "VIREMENT":
        dest = comptes.get(str(operation.compte_destinataire_id))
        source.solde -= operation.montant
        dest.solde   += operation.montant

all_accounts = [compte_mor, compte_theo, compte_eva]

comptes_index = {str(c._id): c for c in all_accounts}

for op in operations:
    apply_operation(op, comptes_index)

ops_insert = db.operations.insert_many([op.to_dict() for op in operations])
for op, operation_id in zip(operations, ops_insert.inserted_ids):
    op._id = operation_id

#----------maj bdd--------------------------
for compte in all_accounts:
    db.comptes.update_one({"_id": compte._id},{"$set": {"solde": compte.solde}})

print('----Data crées avec succes---')
print(f"{db.clients.count_documents({})} clients ajoutés")
print(f"{db.comptes.count_documents({})} comptes ajoutés")
print(f"{db.operations.count_documents({})} opérations ajoutées")


