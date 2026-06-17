from pymongo import MongoClient
from datetime import datetime

client = MongoClient('localhost', 27017)
db = client['bank_db']

#-----réinit---------
db.clients.drop()
db.comptes.drop()
db.operations.drop()

# --------créatin des clients --------------------
clients_data = [
    {"nom":"Diop", 'prenom':'Mor', "email": 'mor.diop@skyblog.fr', "adresse": "3 rue de la pierre en bois" },
    {"nom":"Sarhane", 'prenom':'Théodore', "email": 'theo_du_64@3dx.fr', "adresse": "Salle Connexion" },
    {"nom":"FMS", 'prenom':'Jean-Michel', "email": 'jean.michel@fms-ea.com', "adresse": "Panama" }
]

clients_insert = db.clients.insert_many(clients_data)
client_mor_id = clients_insert.inserted_ids[0]
client_theo_id = clients_insert.inserted_ids[1]
client_fms_id = clients_insert.inserted_ids[2]

# ---------------------création comptes------------
comptes_data = [
    {"numeroCompte": "FR123456789", "solde": 1500000.00, "dateCreation": datetime.now(), "statut": "ACTIF", "clientId": client_mor_id},
    {"numeroCompte": "FR987654321", "solde": 9.00, "dateCreation": datetime.now(), "statut": "ACTIF", "clientId": client_theo_id},
    {"numeroCompte": "FR666666666", "solde": 83000.26, "dateCreation": datetime.now(), "statut": "ACTIF", "clientId": client_theo_id}
]

comptes_insert = db.comptes.insert_many(comptes_data)
compte_mor_id = comptes_insert.inserted_ids[0]
compte_theo_id = comptes_insert.inserted_ids[1]
compte_fms_id = comptes_insert.inserted_ids[2]

#-------------operations------------
operations_data = [
    { "typeOperation": "DEPOT", "montant": 5900, "dateOperation": datetime.now(), "description": "depot salaire en especes",
      "compteSourceId": compte_mor_id, "modePaiement": "Especes" },

    { "typeOperation": "DEPOT", "montant": 57, "dateOperation": datetime.now(), "description": "depot salaire en croquettes",
          "compteSourceId": compte_theo_id, "modePaiement": "Croquettes" },

    { "typeOperation": "RETRAIT", "montant": 50, "dateOperation": datetime.now(), "description": "Retrait distributeur (de croquettes)",
              "compteSourceId": compte_theo_id, "frais": 1.50 },

    { "typeOperation": "VIREMENT", "montant": 850.50, "dateOperation": datetime.now(), "description": "Remboursement resto",
                  "compteSourceId": compte_fms_id,"compteDestinataireId": compte_mor_id, "motif": "Diner celebration de mardi" },
]
db.operations.insert_many(operations_data)

print('----Data crées avec succes---')
print(f" {len(clients_data)} clients ajoutés")
print(f" {len(comptes_data)} comptes ajoutés")
print(f" {len(operations_data)} opérations ajoutés")


