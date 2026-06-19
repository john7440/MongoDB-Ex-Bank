from __future__ import annotations
from typing import Optional, Any


class MongoDocument:
    """
    mixin fournissant to_dict() et from_dict() pour tous les modeles MongoDB
    """
    _fields: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        """Serialize the document to a dictionary suitable for MongoDB

            All fields declared in ``_fields`` are included, except ``_id``
            which is only added when it is not ``None``

            Returns:
            A dictionary representation of the document
        """
        data = {f: getattr(self, f) for f in self._fields if f != "_id"}
        if getattr(self, "_id", None) is not None:
            data["_id"] = self._id
        return data

    @classmethod
    def from_dict(cls, data: dict) -> Optional["MongoDocument"]:
        if not data:
            return None
        return cls(**{f: data.get(f) for f in cls._fields})

    def __repr__(self) -> str:
        attrs = ", ".join(f"{f}={getattr(self, f)!r}" for f in self._fields)
        return f"{self.__class__.__name__}({attrs})"