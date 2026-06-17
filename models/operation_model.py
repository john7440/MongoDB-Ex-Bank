from datetime import datetime


class Operation:
    def __init__(self, type_operation, montant, description, compte_source_id, date_operation=None, _id=None):
        self._id = _id
        self.type_operation = type_operation
        self.montant = montant
        self.date_operation = date_operation or datetime.now()
        self.description = description
        self.compte_source_id = compte_source_id

    def to_dict(self):
        data = {
            "type_operation": self.type_operation,
            "montant": self.montant,
            "date_operation": self.date_operation,
            "description": self.description,
            "compte_source_id": self.compte_source_id
        }
        if self._id: data["_id"] = self._id
        return data

class Deposit(Operation):
    def __init__(self, montant, description, compte_source_id, mode_paiement, date_operation=None, _id=None):
        super().__init__("DEPOT", montant, description, compte_source_id, date_operation, _id)
        self.mode_paiement = mode_paiement

    def to_dict(self):
        data = super().to_dict()
        data["mode_paiement"] = self.mode_paiement
        return data

class Withdrawal(Operation):
    def __init__(self, montant, description, compte_source_id, frais, date_operation=None, _id=None):
        super().__init__("RETRAIT", montant, description, compte_source_id, date_operation, _id)
        self.frais = frais

    def to_dict(self):
        data = super().to_dict()
        data["frais"] = self.frais
        return data

class Transfer(Operation):
    def __init__(self, montant, description, compte_source_id, compte_destinataire_id, motif, date_operation=None, _id=None):
        super().__init__("VIREMENT", montant, description, compte_source_id, date_operation, _id)
        self.compte_destinataire_id = compte_destinataire_id
        self.motif = motif

    def to_dict(self):
        data = super().to_dict()
        data["compte_destinataire_id"] = self.compte_destinataire_id
        data["motif"] = self.motif
        return data