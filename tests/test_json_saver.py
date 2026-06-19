import json

from src.models.airplane import Airplane
from src.storage.json_saver import JSONSaver


def test_add_airplane(tmp_path):
    """
    Проверить добавление самолета в JSON.
    """

    file_path = tmp_path / "airplanes.json"

    saver = JSONSaver()

    saver.FILE_PATH = file_path

    file_path.write_text("[]", encoding="utf-8")

    airplane = Airplane("ABC123", "Spain", 250, 10000)

    saver.add_airplane(airplane)

    with open(file_path, encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 1
    assert data[0]["callsign"] == "ABC123"


def test_delete_airplane(tmp_path):
    """
    Проверить удаление самолета из JSON.
    """

    file_path = tmp_path / "airplanes.json"

    file_path.write_text(
        """
        [
            {
                "callsign": "ABC123",
                "country": "Spain",
                "velocity": 250,
                "altitude": 10000
            }
        ]
        """,
        encoding="utf-8",
    )

    saver = JSONSaver()

    saver.FILE_PATH = file_path

    airplane = Airplane("ABC123", "Spain", 250, 10000)

    saver.delete_airplane(airplane)

    with open(file_path, encoding="utf-8") as file:
        data = json.load(file)

    assert data == []


def test_get_airplanes(tmp_path):
    """
    Проверить получение самолетов из JSON.
    """

    file_path = tmp_path / "airplanes.json"

    expected_data = [
        {
            "callsign": "ABC123",
            "country": "Spain",
            "velocity": 250,
            "altitude": 10000,
        }
    ]

    file_path.write_text(json.dumps(expected_data), encoding="utf-8")

    saver = JSONSaver()

    saver.FILE_PATH = file_path

    result = saver.get_airplanes()

    assert result == expected_data
