from pymongo import MongoClient
from datetime import datetime

client = MongoClient('localhost', 27017)
db = client['bank_db']

#-----réinit---------
db.clients.drop()
db.comptes.drop()
db.operations.drop()

# --------création des clients --------------------
clients_data = [
    {"nom":"Miop", 'prenom':'Dor', "email": 'dor.miop@skyblog.fr', "adresse": "3 rue de la pierre en bois" },
    {"nom":"Sarhane", 'prenom':'Théodore', "email": 'theodort_du_64@3dx.fr', "adresse": "Salle Connexion" },
    {"nom":"Zion-Fiscal", 'prenom':'Eva', "email": 'eva_zion_fiscal@impots.gouv', "adresse": "Panama" }
]

clients_insert = db.clients.insert_many(clients_data)
client_mor_id = clients_insert.inserted_ids[0]
client_theo_id = clients_insert.inserted_ids[1]
client_eva_id = clients_insert.inserted_ids[2]

# ---------------------création comptes------------
comptes_data = [
    {"numero_compte": "FR123456789", "solde": 1500000.00, "date_creation": datetime.now(), "statut": "ACTIF", "client_id": client_mor_id},
    {"numero_compte": "FR987654321", "solde": 9.00, "date_creation": datetime.now(), "statut": "ACTIF", "client_id": client_theo_id},
    {"numero_compte": "FR666666666", "solde": 8300000.26, "date_creation": datetime.now(), "statut": "ACTIF", "client_id": client_eva_id}
]

comptes_insert = db.comptes.insert_many(comptes_data)
compte_mor_id = comptes_insert.inserted_ids[0]
compte_theo_id = comptes_insert.inserted_ids[1]
compte_fms_id = comptes_insert.inserted_ids[2]

#-------------operations------------
operations_data = [
    { "type_operation": "DEPOT", "montant": 5900, "date_operation": datetime.now(), "description": "depot salaire en especes",
      "compte_source_id": compte_mor_id, "mode_paiement": "Especes" },

    { "type_operation": "DEPOT", "montant": 57, "date_operation": datetime.now(), "description": "depot salaire en croquettes",
          "compte_source_id": compte_theo_id, "mode_paiement": "Croquettes" },

    { "type_operation": "RETRAIT", "montant": 50, "date_operation": datetime.now(), "description": "Retrait distributeur (de croquettes)",
              "compte_source_id": compte_theo_id, "frais": 1.50 },

    { "type_operation": "VIREMENT", "montant": 850.50, "date_operation": datetime.now(), "description": "Remboursement resto",
                  "compte_source_id": compte_fms_id,"compte_destinataire_id": compte_mor_id, "motif": "Diner celebration de mardi" },
]
db.operations.insert_many(operations_data)

print('----Data crées avec succes---')
print(f" {len(clients_data)} clients ajoutés")
print(f" {len(comptes_data)} comptes ajoutés")
print(f" {len(operations_data)} opérations ajoutés")


