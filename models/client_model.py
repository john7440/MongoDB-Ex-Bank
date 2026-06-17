class Client:
    def __init__(self, nom, prenom, email, adresse, _id = None):
        self._id = _id
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.adresse = adresse

    def to_dict(self):
        data = {"nom": self.nom,"prenom": self.prenom,"email": self.email,"adresse": self.adresse,}
        if self._id:
            data["_id"] = self._id
        return data

    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        return cls(nom=data.get("nom"),prenom=data.get("prenom"),
            email=data.get("email"),adresse=data.get("adresse"), _id=data.get("_id"))
        