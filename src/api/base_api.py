from abc import ABC, abstractmethod


class BaseAPI(ABC):
    """Абстрактный класс для работы с внешними API."""

    @abstractmethod
    def get_country_coordinates(
        self, country: str
    ) -> tuple[float, float, float, float]:
        """
        Получить координаты страны.

        Args:
            country: Название страны.

        Returns:
            Координаты границ страны.
        """
        pass

    @abstractmethod
    def get_airplanes(self, country: str) -> list[list]:
        """
        Получить информацию о самолетах в воздушном пространстве страны.

        Args:
            country: Название страны.

        Returns:
            Список данных о самолетах.
        """
        pass
