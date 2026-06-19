from typing import Any

import requests

from src.api.base_api import BaseAPI


class AirplanesAPI(BaseAPI):
    """
    Класс для работы с API OpenStreetMap и OpenSky Network.

    Позволяет получать координаты страны и информацию
    о самолетах, находящихся в ее воздушном пространстве.
    """

    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
    OPENSKY_URL = "https://opensky-network.org/api/states/all"

    def get_country_coordinates(
        self,
        country: str,
    ) -> tuple[float, float, float, float]:
        """
        Получить координаты границ страны.

        Args:
            country: Название страны.

        Returns:
            Кортеж координат в формате:
            (south, north, west, east).

        Raises:
            ValueError: Если страна не найдена.
            requests.RequestException: При ошибке запроса.
        """

        params: dict[str, str | int] = {
            "q": country,
            "format": "json",
            "limit": 1,
        }

        headers: dict[str, str] = {"User-Agent": "PythonCoursework"}

        response = requests.get(
            self.NOMINATIM_URL,
            params=params,
            headers=headers,
            timeout=10,
        )

        response.raise_for_status()

        data: list[dict[str, Any]] = response.json()

        if not data:
            raise ValueError("Страна не найдена")

        bbox: list[str] = data[0]["boundingbox"]

        return (
            float(bbox[0]),
            float(bbox[1]),
            float(bbox[2]),
            float(bbox[3]),
        )

    def get_airplanes(self, country: str) -> list[Any]:
        """
        Получить список самолетов над территорией страны.

        Args:
            country: Название страны.

        Returns:
            Список самолетов из API OpenSky.

        Raises:
            requests.RequestException: При ошибке запроса.
        """

        lamin, lamax, lomin, lomax = self.get_country_coordinates(country)

        params: dict[str, float] = {
            "lamin": lamin,
            "lamax": lamax,
            "lomin": lomin,
            "lomax": lomax,
        }

        response = requests.get(
            self.OPENSKY_URL,
            params=params,
            timeout=10,
        )

        response.raise_for_status()

        data: dict[str, Any] = response.json()

        return data.get("states", [])
