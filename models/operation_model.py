from datetime import datetime
from models.mongo_document import MongoDocument


class Operation(MongoDocument):
    _fields = ("type_operation", "montant", "description","compte_source_id", "date_operation", "_id")

    def __init__(self, type_operation: str, montant: float, description: str,compte_source_id,
                        date_operation: datetime = None, _id=None) -> None:
        self._id = _id
        self.type_operation = type_operation
        self.montant = montant
        self.description = description
        self.compte_source_id = compte_source_id
        self.date_operation = date_operation or datetime.now()


class Deposit(Operation):
    _fields = Operation._fields + ("mode_paiement",)

    def __init__(self, montant: float, description: str, compte_source_id,
                 mode_paiement: str, date_operation: datetime = None, _id=None) -> None:
        super().__init__("DEPOT", montant, description, compte_source_id, date_operation, _id)
        self.mode_paiement = mode_paiement


class Withdrawal(Operation):
    _fields = Operation._fields + ("frais",)

    def __init__(self, montant: float, description: str, compte_source_id,
                 frais: float, date_operation: datetime = None, _id=None) -> None:
        super().__init__("RETRAIT", montant, description, compte_source_id, date_operation, _id)
        self.frais = frais


class Transfer(Operation):
    _fields = Operation._fields + ("compte_destinataire_id", "motif")

    def __init__(self, montant: float, description: str, compte_source_id,
                 compte_destinataire_id, motif: str,date_operation: datetime = None, _id=None) -> None:
        super().__init__("VIREMENT", montant, description, compte_source_id, date_operation, _id)
        self.compte_destinataire_id = compte_destinataire_id
        self.motif = motif