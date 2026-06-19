from src.models.airplane import Airplane
from src.utils.filters import get_top_airplanes


def test_top_airplanes():
    """
    Проверить корректность получения топа самолетов.
    """

    airplanes = [
        Airplane("A", "Spain", 200, 1000),
        Airplane("B", "Spain", 200, 3000),
        Airplane("C", "Spain", 200, 2000),
    ]

    result = get_top_airplanes(airplanes, 2)

    assert result[0].altitude == 3000
