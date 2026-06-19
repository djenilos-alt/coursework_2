from src.models.airplane import Airplane


def sort_airplanes(airplanes: list[Airplane]):
    """
    Отсортировать самолеты по высоте полета.

    Args:
        airplanes: Список самолетов.

    Returns:
        Отсортированный список самолетов по убыванию высоты.
    """

    return sorted(airplanes, key=lambda x: x.altitude, reverse=True)


def get_top_airplanes(airplanes: list[Airplane], top_n: int):
    """
    Получить топ N самолетов по высоте.

    Args:
        airplanes: Список самолетов.
        top_n: Количество самолетов для вывода.

    Returns:
        Список самолетов с наибольшей высотой полета.
    """

    return sort_airplanes(airplanes)[:top_n]


def filter_by_country(airplanes: list[Airplane], country: str):
    """
    Отфильтровать самолеты по стране регистрации.

    Args:
        airplanes: Список самолетов.
        country: Название страны регистрации.

    Returns:
        Список самолетов указанной страны регистрации.
    """

    return [
        airplane
        for airplane in airplanes
        if airplane.country.lower() == country.lower()
    ]
