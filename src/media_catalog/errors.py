class CatalogError(Exception):
    """Базовая ошибка медиатеки"""

class InvalidItemError(CatalogError):
    """Нарушены требования к записи."""


class DuplicateIdError(CatalogError):
    """Идентификатор уже занят."""


class ItemNotFoundError(CatalogError):
    """Запись отсутствует."""


class UnsupportedVersionError(CatalogError):
    """Неизвестная версия формата."""


class CorruptFileError(CatalogError):
    """Документ не соответствует схеме."""