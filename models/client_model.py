from models.mongo_document import MongoDocument

class Client(MongoDocument):
    _fields = ("nom", "prenom", "email", "adresse", "_id")

    def __init__(self, nom: str, prenom: str, email: str, adresse: str, _id=None) -> None:
        self._id = _id
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.adresse = adresse