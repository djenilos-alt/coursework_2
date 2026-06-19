from abc import ABC, abstractmethod


class BaseStorage(ABC):
    """Абстрактный класс для работы с хранилищем данных."""

    @abstractmethod
    def add_airplane(self, airplane):
        """
        Добавить самолет в хранилище.

        Args:
            airplane: Объект самолета.
        """
        pass

    @abstractmethod
    def get_airplanes(self):
        """
        Получить все самолеты из хранилища.

        Returns:
            Список самолетов.
        """
        pass

    @abstractmethod
    def delete_airplane(self, airplane):
        """
        Удалить самолет из хранилища.

        Args:
            airplane: Объект самолета.
        """
        pass
