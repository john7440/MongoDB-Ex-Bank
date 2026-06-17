from pymongo import MongoClient

def get_db():
    try:
        client = MongoClient('mongodb://localhost:27017/')
        return client['bank_db']
    except Exception as e:
        print("Erreur de connexion à MongoDB:", e)
        exit()

db = get_db()