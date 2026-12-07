from dataclasses import dataclass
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

        elif type(self.year) is not int or self.year < 1 or self.year > 2026:
            raise InvalidItemError("Год должен быть целым числом")
        
        elif type(self.item_id) is not str or not self.item_id.strip():
            raise InvalidItemError("Item_id должен быть строкой с непробельными символами")
        
        elif type(self.name) is not str or not self.name.strip():
            raise InvalidItemError("Имя должно быть строкой с непробельными символами")
        
        elif type(self.category) is not str or not self.category.strip():
            raise InvalidItemError("Категория должна быть строкой с непробельными символами")
        
        elif type(self.media_type) is not str or not self.media_type.strip():
            raise InvalidItemError("Media_type должен быть строкой с непробельными символами")
        
if __name__ == "__main__":
    film = MediaItem("F01", "Солярис", "Фантастика", 1972, "Фильм", 167)
    print(film)