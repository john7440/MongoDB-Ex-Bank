from pymongo import MongoClient
from datetime import datetime

client = MongoClient('localhost', 27017)
db = client['bank_db']

#-----réinit---------
db.clients.drop()
db.comptes.drop()

# --------créatin des clients --------------------
clients_data = [
    {"nom":"Diop", 'prenom':'Mor', "email": 'mor.diop@skyblog.fr', "adresse": "3 rue de la pierre en bois" },
    {"nom":"Sarhane", 'prenom':'Théodore', "email": 'theo_du_64@3dx.fr', "adresse": "Salle Connexion" }
]

clients_insert = db.clients.insert_many(clients_data)
client_mor_id = clients_insert.inserted_ids[0]
client_theo_id = clients_insert.inserted_ids[1]

# ---------------------création comptes------------
comptes_data = [
    {"numeroCompte": "FR123456789", "solde": 1500000.00, "dateCreation": datetime.now(), "statut": "ACTIF", "clientId": client_mor_id},
    {"numeroCompte": "FR987654321", "solde": 9.00, "dateCreation": datetime.now(), "statut": "ACTIF", "clientId": client_theo_id}
]

