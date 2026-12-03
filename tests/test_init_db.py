import copy
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from database import init_db


class FakeCollection:
    """Model insert-only collections without a MongoDB server."""

    def __init__(self):
        self.documents = []
        self.fail_inserts = False

    def find_one(self, query, projection):
        return self.documents[0] if self.documents else None

    def insert_many(self, documents):
        if self.fail_inserts:
            raise RuntimeError("injected insert failure")
        for document in documents:
            if any(row["_id"] == document["_id"] for row in self.documents):
                raise ValueError("duplicate id")
            self.documents.append(copy.deepcopy(document))


def database():
    return SimpleNamespace(
        clients=FakeCollection(), comptes=FakeCollection(), operations=FakeCollection()
    )


class SeedDemoDataTests(unittest.TestCase):
    def test_seed_creates_linked_fixture_and_second_run_is_a_noop(self):
        db = database()
        self.assertTrue(init_db.seed_demo_data(db))
        self.assertEqual((len(db.clients.documents), len(db.comptes.documents),
                          len(db.operations.documents)), (3, 3, 4))
        client_ids = {row["_id"] for row in db.clients.documents}
        accounts = {row["_id"]: row for row in db.comptes.documents}
        self.assertEqual({row["client_id"] for row in accounts.values()}, client_ids)
        transfer = next(row for row in db.operations.documents if row["type_operation"] == "VIREMENT")
        self.assertIn(transfer["compte_source_id"], accounts)
        self.assertIn(transfer["compte_destinataire_id"], accounts)
        self.assertAlmostEqual(db.comptes.documents[1]["solde"], 14.50)
        snapshot = copy.deepcopy(vars(db))
        self.assertFalse(init_db.seed_demo_data(db))
        for name, old in snapshot.items():
            self.assertEqual(getattr(db, name).documents, old.documents)

    def test_existing_data_in_any_collection_prevents_all_inserts(self):
        for name in ("clients", "comptes", "operations"):
            with self.subTest(collection=name):
                db = database()
                getattr(db, name).documents.append({"_id": "existing", "untouched": True})
                self.assertFalse(init_db.seed_demo_data(db))
                for other, collection in vars(db).items():
                    expected = [{"_id": "existing", "untouched": True}] if other == name else []
                    self.assertEqual(collection.documents, expected)

    def test_partial_seed_is_never_repaired_by_overwriting_records(self):
        db = database()
        db.comptes.fail_inserts = True
        with self.assertRaisesRegex(RuntimeError, "injected insert failure"):
            init_db.seed_demo_data(db)
        clients = copy.deepcopy(db.clients.documents)
        db.comptes.fail_inserts = False
        self.assertFalse(init_db.seed_demo_data(db))
        self.assertEqual(db.clients.documents, clients)
        self.assertEqual(db.comptes.documents, [])
        self.assertEqual(db.operations.documents, [])

    @patch.object(init_db, "MongoClient")
    def test_command_is_explicit_and_uses_the_expected_local_database(self, client):
        db = database()
        client.return_value.__enter__.return_value = {"bank_db": db}
        init_db.main()
        client.assert_called_once_with("localhost", 27017)
        self.assertEqual(len(db.clients.documents), 3)


if __name__ == "__main__":
    unittest.main()
