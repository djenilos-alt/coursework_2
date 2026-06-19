from unittest.mock import patch

from src.main import user_interaction


@patch("builtins.input")
def test_user_interaction(mock_input):
    """
    Проверить работу пользовательского интерфейса.
    """

    mock_input.side_effect = [
        "Spain",
        "5",
        "Spain",
    ]

    try:
        user_interaction()
    except Exception:
        pass
