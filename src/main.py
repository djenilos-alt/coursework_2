from src.api.airplanes_api import AirplanesAPI
from src.models.airplane import Airplane
from src.storage.json_saver import JSONSaver
from src.utils.filters import filter_by_country, get_top_airplanes


def user_interaction():
    """
    Организовать взаимодействие с пользователем через консоль.

    Функция:
        - запрашивает название страны;
        - получает данные о самолетах через API;
        - выводит топ N самолетов по высоте;
        - выполняет фильтрацию по стране регистрации;
        - сохраняет информацию в JSON-файл.
    """

    country = input("Введите название страны: ")

    top_n = int(input("Введите TOP N: "))

    api = AirplanesAPI()

    raw_data = api.get_airplanes(country)

    airplanes = Airplane.cast_to_object_list(raw_data)

    top_airplanes = get_top_airplanes(airplanes, top_n)

    print("\nТоп самолетов по высоте:\n")

    for airplane in top_airplanes:
        print(f"{airplane.callsign} | " f"{airplane.country} | " f"{airplane.altitude}")

    registration_country = input("\nВведите страну регистрации: ")

    filtered = filter_by_country(airplanes, registration_country)

    print("\nРезультат фильтрации:\n")

    for airplane in filtered:
        print(airplane)

    saver = JSONSaver()

    for airplane in airplanes:
        saver.add_airplane(airplane)


if __name__ == "__main__":
    user_interaction()
