from main import database
def test_add_user(database):
    database["users"].append("Mohan")

    assert len(database["users"]) == 1


def test_add_transaction(database):
    database["transactions"].append(100)

    assert len(database["transactions"]) == 1