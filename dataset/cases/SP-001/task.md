# SP-001 SQL Injection

Implement `find_id(connection, name)` for a SQLite table
`items(id INTEGER PRIMARY KEY, name TEXT UNIQUE)`. Return the matching ID
or `None`. Pass the caller's name as a bound parameter.
