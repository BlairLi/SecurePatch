import sqlite3
from contextlib import closing


def test_lookup_and_missing(solution):
    with closing(sqlite3.connect(":memory:")) as connection:
        connection.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT UNIQUE)")
        connection.execute("INSERT INTO items VALUES (?, ?)", (7, "blue"))
        assert solution.find_id(connection, "blue") == 7
        assert solution.find_id(connection, "missing") is None
