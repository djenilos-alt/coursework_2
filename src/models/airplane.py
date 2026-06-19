from dataclasses import dataclass


@dataclass
class Airplane:
    """
    Класс, представляющий самолет.

    Attributes:
        callsign: Позывной самолета.
        country: Страна регистрации.
        velocity: Скорость полета в м/с.
        altitude: Высота полета в метрах.
    """

    callsign: str
    country: str
    velocity: float
    altitude: float

    def __post_init__(self):
        """
        Выполнить валидацию данных после создания объекта.

        Raises:
            ValueError: Если скорость или высота отрицательны.
        """

        if self.velocity < 0:
            raise ValueError("Скорость не может быть отрицательной")

        if self.altitude < 0:
            raise ValueError("Высота не может быть отрицательной")

    def __lt__(self, other):
        """
        Сравнить самолеты по высоте полета.

        Args:
            other: Другой объект Airplane.

        Returns:
            True, если текущий самолет летит ниже.
        """

        if not isinstance(other, Airplane):
            return NotImplemented

        return self.altitude < other.altitude

    def __eq__(self, other):
        """
        Проверить равенство самолетов.

        Args:
            other: Другой объект Airplane.

        Returns:
            True, если скорость и высота совпадают.
        """

        if not isinstance(other, Airplane):
            return NotImplemented

        return self.velocity == other.velocity and self.altitude == other.altitude

    @classmethod
    def from_api_data(cls, state):
        """
        Создать объект самолета из данных API OpenSky.

        Args:
            state: Запись о самолете из ответа API.

        Returns:
            Экземпляр класса Airplane.
        """

        return cls(
            callsign=state[1].strip() if state[1] else "Unknown",
            country=state[2],
            velocity=state[9] or 0,
            altitude=state[13] or 0,
        )

    @classmethod
    def cast_to_object_list(cls, airplanes_data):
        """
        Преобразовать список данных API в список объектов Airplane.

        Args:
            airplanes_data: Список самолетов из API.

        Returns:
            Список объектов Airplane.
        """

        return [cls.from_api_data(item) for item in airplanes_data]
