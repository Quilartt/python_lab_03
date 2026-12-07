from .catalog import Catalog
from .model import MediaItem
from .errors import CatalogError

from .storage import save, load


def read_item() -> MediaItem:
    """Запросить поля у пользователя и создать медиазапись."""
    item_id = input("ID: ").strip()
    name = input("Название: ").strip()
    category = input("Категория: ").strip()
    year = int(input("Год выпуска: "))
    media_type = input("Вид медиа (например, фильм, музыка, подкаст, аудиокнига): ").strip()
    duration_minutes = int(input("Продолжительность в минутах: "))

    return MediaItem(item_id, name, category, year, media_type, duration_minutes)


def main() -> None:
    """Показывать меню и выполнять действия до выбора выхода."""
    catalog = Catalog()

    while True:
        print(
            "\n1 - показать все записи\n"
            "2 - добавить запись\n"
            "3 - сохранить каталог в JSON\n"
            "4 - загрузить каталог из JSON\n"
            "5 - найти запись по ID\n"
            "6 - найти записи по названию\n"
            "7 - найти записи по категории\n"
            "8 - удалить запись по ID\n"
            "0 - выйти"
        )
        choice = input("Выберите действие: ").strip()

        if choice == "0":
            return 

        elif choice == "1":
            for item in catalog:
                print(item)

        elif choice == "2":
            try:
                catalog.add(read_item())
            except (CatalogError, ValueError) as error:
                print(error)
            else:
                print("Запись добавлена")

        elif choice == "3":
            path = input("Введите локальный путь сохранения файла: ").strip()
            try: 
                save(catalog, path)
            except OSError as error:
                print(error)
            else:
                print(f"Каталог сохранен в {path}")

        elif choice == "4":
            path = input("Путь к JSON-файлу: ").strip()
            try:
                catalog = load(path)
            except (OSError, CatalogError) as error:
                print(error)
            else:
                print(f"Загружено записей: {len(catalog)}")

        elif choice == "5":
            try:
                print(catalog.get(input("Введите ID для поиска: ").strip()))
            except CatalogError as error:
                print(error)

        elif choice == "6":
            print(catalog.find_by_name(input("Введите название для поиска: ").strip()))

        elif choice == "7":
            print(catalog.find_by_category(input("Введите категорию для поиска: ").strip()))

        elif choice == "8":
            item_id = input("Введите ID для удаления: ").strip()
            try:
                catalog.remove(item_id)
            except CatalogError as error:
                print(error)
            else:
                print(f"Запись {item_id} удалена.")

        else:
            print("Введенный вариант не доступен, выберите из (0-8)")
             
if __name__ == "__main__":
    main()