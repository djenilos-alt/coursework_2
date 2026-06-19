import pytest
from unittest.mock import Mock, patch

from src.api.airplanes_api import AirplanesAPI


@patch("src.api.airplanes_api.requests.get")
def test_get_country_coordinates(mock_get):
    """
    Проверить получение координат страны.
    """

    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "boundingbox": [
                "36.0",
                "43.8",
                "-9.3",
                "3.3",
            ]
        }
    ]

    mock_response.raise_for_status.return_value = None

    mock_get.return_value = mock_response

    api = AirplanesAPI()

    result = api.get_country_coordinates("Spain")

    assert result == (
        36.0,
        43.8,
        -9.3,
        3.3,
    )


@patch("src.api.airplanes_api.requests.get")
def test_get_airplanes(mock_get):
    """
    Проверить получение списка самолетов.
    """

    country_response = Mock()
    country_response.json.return_value = [
        {
            "boundingbox": [
                "36.0",
                "43.8",
                "-9.3",
                "3.3",
            ]
        }
    ]

    country_response.raise_for_status.return_value = None

    airplanes_response = Mock()
    airplanes_response.json.return_value = {"states": [["abc", "IBE123", "Spain"]]}

    airplanes_response.raise_for_status.return_value = None

    mock_get.side_effect = [
        country_response,
        airplanes_response,
    ]

    api = AirplanesAPI()

    result = api.get_airplanes("Spain")

    assert len(result) == 1
    assert result[0][1] == "IBE123"

@patch("src.api.airplanes_api.requests.get")
def test_country_not_found(mock_get):
    """
    Проверить ошибку при отсутствии страны.
    """

    response = Mock()

    response.json.return_value = []

    response.raise_for_status.return_value = None

    mock_get.return_value = response

    api = AirplanesAPI()

    with pytest.raises(ValueError):
        api.get_country_coordinates("Unknown")
