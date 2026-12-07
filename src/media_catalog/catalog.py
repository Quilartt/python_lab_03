from collections.abc import Iterator, Mapping
from types import MappingProxyType

from .errors import DuplicateIdError, ItemNotFoundError, InvalidItemError
from .model import MediaItem


class Catalog:
    """Каталог с поиском по ID и обходом записей в порядке добавления."""

    def __init__(self) -> None:
        """Создать пустой каталог."""
        self._items: dict[str, MediaItem] = {}
        self._categories: dict[str, dict[str, MediaItem]] = {}

    def add(self, item: MediaItem) -> None:
        """Добавить медиазапись с ещё не занятым ID."""
        if not isinstance(item, MediaItem):
            raise InvalidItemError("Объект должен быть медиаобъектом")
        if item.item_id in self._items:
            raise DuplicateIdError(f"ID: {item.item_id} уже занят")
        self._items[item.item_id] = item
        if item.category not in self._categories:
            self._categories[item.category] = {}
        self._categories[item.category][item.item_id] = item

    def get(self, item_id: str) -> MediaItem:
        """Вернуть медиазапись по ID или вызвать ItemNotFoundError."""
        if item_id not in self._items:
            raise ItemNotFoundError(f"Медиафайл с ID: {item_id} не найден")
        return self._items[item_id]

    def remove(self, item_id: str) -> None:
        """Удалить запись по ID или вызвать ItemNotFoundError."""
        if item_id not in self._items:
            raise ItemNotFoundError(f"Ошибка удаления: Медиафайл с ID {item_id} не найден")
        item = self._items.pop(item_id)
        group = self._categories[item.category]
        del group[item_id]
        if not group:
            del self._categories[item.category]

    def find_by_category(self, category: str) -> list[MediaItem]:
        """Вернуть новый список записей указанной категории."""
        return list(self._categories.get(category, {}).values())

    def find_by_name(self, query: str) -> list[MediaItem]:
        """Вернуть записи, чьи названия содержат запрос без учёта регистра."""
        matches = []
        query = query.casefold()
        for item in self._items.values():
            if query in item.name.casefold():
                matches.append(item)
        return matches

    def view(self) -> Mapping[str, MediaItem]:
        """Вернуть представление записей по ID только для чтения."""
        return MappingProxyType(self._items)

    @property
    def items(self) -> Mapping[str, MediaItem]:
        """Предоставить доступ к записям по ID."""
        return self.view()

    def __len__(self) -> int:
        """Вернуть количество записей."""
        return len(self._items)

    def __contains__(self, item_id: str) -> bool:
        """Проверить, есть ли запись с указанным ID."""
        return item_id in self._items

    def __iter__(self) -> Iterator[MediaItem]:
        """Вернуть итератор по записям в порядке добавления."""
        return iter(self._items.values())
