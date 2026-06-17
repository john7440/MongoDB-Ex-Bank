from datetime import datetime

class Account:
    def __init__(self, numero_compte, solde, statut, client_id, date_creation=None, _id=None):
        self._id = _id
        self.numero_compte = numero_compte
        self.solde = solde
        self.date_creation = date_creation or datetime.now()
        self.statut = statut
        self.client_id = client_id

    def to_dict(self):
        data = {
            "numero_compte": self.numero_compte,
            "solde": self.solde,
            "date_creation": self.date_creation,
            "statut": self.statut,
            "client_id": self.client_id
        }
        if self._id: data["_id"] = self._id
        return data

    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        return cls(numero_compte=data.get("numero_compte"), solde=data.get("solde"), date_creation=data.get("date_creation"),
                   statut=data.get("statut"), client_id=data.get("client_id"), _id=data.get("_id"))