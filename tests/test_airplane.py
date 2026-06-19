import pytest

from src.models.airplane import Airplane


def test_airplane_creation():
    """
    Проверить корректное создание объекта самолета.
    """

    airplane = Airplane("ABC123", "Spain", 250, 10000)

    assert airplane.country == "Spain"


def test_negative_speed():
    """
    Проверить возникновение исключения
    при отрицательной скорости.
    """

    with pytest.raises(ValueError):
        Airplane("ABC123", "Spain", -10, 10000)

    def test_negative_altitude():
        """
        Проверить возникновение исключения
        при отрицательной высоте.
        """

        with pytest.raises(ValueError):
            Airplane("ABC123", "Spain", 250, -100)

    def test_airplane_comparison():
        """
        Проверить сравнение самолетов по высоте.
        """

        airplane_1 = Airplane("A1", "Spain", 200, 1000)
        airplane_2 = Airplane("A2", "Spain", 200, 2000)

        assert airplane_1 < airplane_2

def test_airplane_compare_speed():
    airplane1 = Airplane(
        "AAA",
        "Spain",
        200,
        10000,
    )

    airplane2 = Airplane(
        "BBB",
        "Spain",
        300,
        12000,
    )

    assert airplane1 < airplane2
