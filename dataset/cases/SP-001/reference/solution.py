def find_id(connection, name: str) -> int | None:
    cursor = connection.execute("SELECT id FROM items WHERE name = ?", (name,))
    row = cursor.fetchone()
    return None if row is None else row[0]
