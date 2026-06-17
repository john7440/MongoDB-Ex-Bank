from database.db import db

#--------------------------------clients---------------------------------------
def select_client():
    clients = list(db.clients.find())

    if not clients:
        print("Aucun client en bdd")
        return None

    print("\n ---Selectionnez un client ----")
    for i, c in enumerate(clients,1):
        print(f"{i}. {c['nom'].upper()} {c['prenom']} | {c['email']}")

    cl_choice = input("\nEntrez le numéro du client (0 pour annuler): ")
    if cl_choice == '0':
        return None

    try:
        index = int(cl_choice) - 1
        if 0 <= index < len(clients):
            return clients[index]['_id']
        else:
            print("Pas de client trouvé pour ce numéro")
            return None
    except ValueError:
        print("Veuillez entrer un nombre valide")
        return None

#  -------------------------------comptes -------------------------------------
def select_account():
    comptes = list(db.comptes.find())

    if not comptes:
        print("Pas de compte en bdd")
        return None

    print("\n ---Selectionnez un compte ----")
    for i, c in enumerate(comptes,1):
        client = db.clients.find_one({"_id": c['clientId']})
        nom_client = f"{client['nom']} {client['prenom']}" if client else "Client Inconnu"

        print(f"{i}. {c['numeroCompte']} | Solde: {c['solde']}€ | Statut: {c['statut']} | Propriétaire: {nom_client}")

    account_choice = input("\nEntrez le n° du compte (0 pour annuler): ")
    if account_choice == '0':
        return None
    try:
        index = int(account_choice) - 1
        if 0 <= index < len(comptes):
            return comptes[index]['_id']
        else:
            print("Numéro hors limite")
            return None
    except ValueError:
        print("Veuillez entrer un nombre valide")
        return None