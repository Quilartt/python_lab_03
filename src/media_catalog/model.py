from dataclasses import dataclass
from datetime import date

from .errors import InvalidItemError

@dataclass(frozen=True)
class MediaItem:
    """Неизменяемая медиазапись с идентификатором, видом и длительностью."""

    item_id: str
    name: str
    category: str
    year: int
    media_type: str
    duration_minutes: int

    def __post_init__(self) -> None:
        """Проверить поля и вызвать InvalidItemError при неверных данных."""
        if type(self.duration_minutes) is not int or self.duration_minutes <= 0:
            raise InvalidItemError("Длительность должна быть целым числом больше нуля")

        if type(self.year) is not int or not 1 <= self.year <= date.today().year:
            raise InvalidItemError("Год выпуска должен быть целым числом от 1 до текущего года")

        if type(self.item_id) is not str or not self.item_id.strip():
            raise InvalidItemError("Item_id должен быть строкой с непробельными символами")

        if type(self.name) is not str or not self.name.strip():
            raise InvalidItemError("Имя должно быть строкой с непробельными символами")

        if type(self.category) is not str or not self.category.strip():
            raise InvalidItemError("Категория должна быть строкой с непробельными символами")

        if type(self.media_type) is not str or not self.media_type.strip():
            raise InvalidItemError("Media_type должен быть строкой с непробельными символами")
