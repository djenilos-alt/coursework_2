import json
from pathlib import Path

from src.models.airplane import Airplane


class JSONSaver:
    """
    Класс для сохранения информации о самолетах в JSON-файл.
    """

    FILE_PATH = Path("data/airplanes.json")

    def __init__(self):
        """
        Создать файл хранения, если он отсутствует.
        """

        self.FILE_PATH.parent.mkdir(exist_ok=True)

        if not self.FILE_PATH.exists():
            self.FILE_PATH.write_text("[]", encoding="utf-8")

    def get_airplanes(self):
        """
        Получить все записи о самолетах из JSON-файла.

        Returns:
            Список словарей с данными самолетов.
        """

        with open(self.FILE_PATH, encoding="utf-8") as file:
            return json.load(file)

    def add_airplane(self, airplane: Airplane):
        """
        Добавить самолет в JSON-файл.

        Args:
            airplane: Объект класса Airplane.
        """

        airplanes = self.get_airplanes()

        airplanes.append(airplane.__dict__)

        with open(self.FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(airplanes, file, ensure_ascii=False, indent=4)

    def delete_airplane(self, airplane: Airplane):
        """
        Удалить самолет из JSON-файла.

        Args:
            airplane: Объект класса Airplane.
        """

        airplanes = self.get_airplanes()

        airplanes = [
            item for item in airplanes if item["callsign"] != airplane.callsign
        ]

        with open(self.FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(airplanes, file, ensure_ascii=False, indent=4)
