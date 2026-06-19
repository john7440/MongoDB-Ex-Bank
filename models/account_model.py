from datetime import datetime
from models.mongo_document import MongoDocument


class Account(MongoDocument):
    _fields = ("numero_compte", "solde", "statut", "client_id", "date_creation", "_id")

    def __init__(self, numero_compte: str, solde: float, statut: str,client_id, date_creation: datetime = None, _id=None) -> None:
        self._id = _id
        self.numero_compte = numero_compte
        self.solde = solde
        self.statut = statut
        self.client_id = client_id
        self.date_creation = date_creation or datetime.now()