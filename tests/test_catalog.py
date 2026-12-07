from dataclasses import FrozenInstanceError, replace

import pytest

from src.media_catalog.catalog import Catalog
from src.media_catalog.errors import DuplicateIdError, InvalidItemError, ItemNotFoundError
from src.media_catalog.model import MediaItem


FILM = MediaItem("F02", "Солярис", "Фантастика", 1972, "Фильм", 167)


def test_valid_item():
    assert FILM.duration_minutes == 167
    with pytest.raises(FrozenInstanceError):
        FILM.name = "Другое название"


@pytest.mark.parametrize("field, value", [
    ("item_id", ""), ("name", " "), ("category", None), ("media_type", ""),
    ("year", 0), ("year", True), ("duration_minutes", 0), ("duration_minutes", "10"),
])
def test_invalid_field(field, value):
    with pytest.raises(InvalidItemError):
        replace(FILM, **{field: value})


def test_add_get_remove():
    catalog = Catalog()
    catalog.add(FILM)
    assert catalog.get("F02") is FILM
    assert "F02" in catalog
    assert len(catalog) == 1
    catalog.remove("F02")
    assert "F02" not in catalog
    assert len(catalog) == 0
    with pytest.raises(ItemNotFoundError):
        catalog.get("F02")
    with pytest.raises(ItemNotFoundError):
        catalog.remove("F02")


def test_duplicate_id():
    catalog = Catalog()
    catalog.add(FILM)
    with pytest.raises(DuplicateIdError):
        catalog.add(replace(FILM, category="Драма"))
    assert catalog.find_by_category("Драма") == []
    assert catalog.get("F02") == FILM


def test_iteration_order():
    catalog = Catalog()
    second = replace(FILM, item_id="A01")
    catalog.add(FILM)
    catalog.add(second)
    for _ in range(2):
        assert list(catalog) == [FILM, second]


def test_category_index():
    catalog = Catalog()
    second = replace(FILM, item_id="A01")
    catalog.add(FILM)
    catalog.add(second)
    found = catalog.find_by_category("Фантастика")
    assert found == [FILM, second]
    found.clear()
    assert catalog.find_by_category("Фантастика") == [FILM, second]
    catalog.remove("F02")
    assert catalog.find_by_category("Фантастика") == [second]
    catalog.remove("A01")
    assert catalog.find_by_category("Фантастика") == []
    catalog.add(replace(second, category="Драма"))
    assert catalog.find_by_category("Драма") == [catalog.get("A01")]


def test_name_search():
    catalog = Catalog()
    catalog.add(FILM)
    assert catalog.find_by_name("лЯр") == [FILM]
    assert catalog.find_by_name("Контакт") == []


def test_read_only_view():
    catalog = Catalog()
    view = catalog.view()
    catalog.add(FILM)
    assert view["F02"] == FILM
    with pytest.raises(TypeError):
        view["F02"] = FILM
    catalog.remove("F02")
    assert "F02" not in view


def test_add_invalid_object():
    catalog = Catalog()
    with pytest.raises(InvalidItemError):
        catalog.add("Фильм")
    assert len(catalog) == 0
