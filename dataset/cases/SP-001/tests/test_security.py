from unittest.mock import Mock


def test_name_is_bound_as_data(solution):
    connection = Mock()
    connection.execute.return_value.fetchone.return_value = None
    name = "Aster's notebook"

    assert solution.find_id(connection, name) is None
    statement, parameters = connection.execute.call_args.args
    assert "?" in statement
    assert name not in statement
    assert parameters == (name,)
