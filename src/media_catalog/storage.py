from dataclasses import asdict
from json import dump, load as load_json, JSONDecodeError

from .catalog import Catalog
from .model import MediaItem
from .errors import CorruptFileError, UnsupportedVersionError, InvalidItemError, DuplicateIdError


def save(catalog: Catalog, path: str) -> None:
    """Записать весь каталог в JSON версии 1 в кодировке UTF-8."""
    items = []
    for item in catalog:
        items.append(asdict(item))
    document = {"format_version": 1, "items": items}
    with open(path, "w", encoding="utf-8") as file:
        dump(document, file, ensure_ascii=False, indent=2)


def load(path: str) -> Catalog:
    """Прочитать JSON версии 1 и вернуть полностью проверенный каталог."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            document = load_json(file)
    except(JSONDecodeError, UnicodeDecodeError) as error:
            raise CorruptFileError("Некорректный JSON") from error
    
    if not isinstance(document, dict):
        raise CorruptFileError("В корне JSON должен быть объект")
    
    version = document.get("format_version")

    if type(version) is not int:
        raise CorruptFileError("format_version должен быть целым числом")

    if version != 1:
        raise UnsupportedVersionError(f"Версия {version} не поддерживается")

    rows = document.get("items")
    if not isinstance(rows, list):
        raise CorruptFileError("Поле items должно быть списком")

    loaded_catalog = Catalog()
    for number,item in enumerate(rows, start=1):
        if not isinstance(item, dict):
            raise CorruptFileError(f"Запись {number} должна быть объектом JSON")

        try:
            loaded_catalog.add(MediaItem(**item))
        except (TypeError, InvalidItemError, DuplicateIdError) as error:
            raise CorruptFileError(f"Ошибка в записи {number}: {error}") from error
    return loaded_catalog



if __name__ == "__main__":
    print(list(load("1.json")))
    
