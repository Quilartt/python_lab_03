from collections.abc import Iterator

from .errors import DuplicateIdError, ItemNotFoundError, InvalidItemError
from .model import MediaItem


class Catalog:
    """Каталог с поиском по ID и обходом записей в порядке добавления."""

    def __init__(self) -> None:
        """Создать пустой каталог."""
        self.items: dict[str, MediaItem] = {}

    def add(self, item: MediaItem) -> None:
        """Добавить медиазапись с ещё не занятым ID."""
        if not isinstance(item, MediaItem):
            raise InvalidItemError("Объект должен быть медиаобъектом")
        if item.item_id in self.items:
            raise DuplicateIdError(f"ID: {item.item_id} уже занят")
        self.items[item.item_id] = item

    def get(self, item_id: str) -> MediaItem:
        """Вернуть медиазапись по ID или вызвать ItemNotFoundError."""
        if item_id not in self.items:
            raise ItemNotFoundError(f"Медиафайл с ID: {item_id} не найден")
        return self.items[item_id]

    def remove(self, item_id: str) -> None:
        """Удалить запись по ID или вызвать ItemNotFoundError."""
        if item_id not in self.items:
            raise ItemNotFoundError(f"Ошибка удаления: Медиафайл с ID {item_id} не найден")
        del(self.items[item_id])

    def find_by_category(self, category: str) -> list[MediaItem]:
        """Вернуть новый список записей указанной категории."""
        matches = []
        for item in self.items.values():
            if item.category == category:
                matches.append(item)
        return matches

    def find_by_name(self, query: str) -> list[MediaItem]:
        """Вернуть записи, чьи названия содержат запрос без учёта регистра."""
        matches = []
        for item in self.items.values():
            if query.lower() in item.name.lower():
                matches.append(item)
        return matches

    def __len__(self) -> int:
        """Вернуть количество записей."""
        return len(self.items)

    def __contains__(self, item_id: str) -> bool:
        """Проверить, есть ли запись с указанным ID."""
        return item_id in self.items

    def __iter__(self) -> Iterator[MediaItem]:
        """Вернуть итератор по записям в порядке добавления."""
        return iter(self.items.values())


if __name__ == "__main__":
    catalog = Catalog()
    film = MediaItem("F01", "Солярис", "Фантастика", 1972, "Фильм", 167)
    catalog.add(film)
    print(catalog.find_by_category("Фантастика"))
    print(catalog.find_by_name("Сол"))
    print(len(catalog))      # 1
    print("F01" in catalog)  # True
    print("F99" in catalog)  # False
    for item in catalog:
        print(item.name)     # Солярис