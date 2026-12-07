import json
from dataclasses import asdict, replace

import pytest

from src.media_catalog.catalog import Catalog
from src.media_catalog.errors import CorruptFileError, UnsupportedVersionError
from src.media_catalog.model import MediaItem
from src.media_catalog.storage import load, save


FILM = MediaItem("F01", "Солярис", "Фантастика", 1972, "Фильм", 167)


def test_round_trip(tmp_path):
    catalog = Catalog()
    catalog.add(FILM)
    path = tmp_path / "media.json"
    save(catalog, str(path))
    document = json.loads(path.read_text(encoding="utf-8"))
    assert document == {"format_version": 1, "items": [asdict(FILM)]}
    restored = load(str(path))
    assert list(restored) == [FILM]
    assert restored.find_by_category("Фантастика") == [FILM]


@pytest.mark.parametrize("content", [b"{", b"\xff", b"[]", b'{"format_version":1,"items":{}}'])
def test_corrupt_file(tmp_path, content):
    path = tmp_path / "media.json"
    path.write_bytes(content)
    with pytest.raises(CorruptFileError):
        load(str(path))


def test_unknown_version(tmp_path):
    path = tmp_path / "media.json"
    path.write_text('{"format_version": 100, "items": []}', encoding="utf-8")
    with pytest.raises(UnsupportedVersionError):
        load(str(path))


@pytest.mark.parametrize("bad_row", [
    dict(asdict(FILM), year=0),
    dict(asdict(FILM), item_id="A"),
    {"item_id": "B"},
])
def test_bad_record_in_middle(tmp_path, bad_row):
    catalog = Catalog()
    catalog.add(FILM)
    first = asdict(replace(FILM, item_id="A", category="Драма"))
    last = asdict(replace(FILM, item_id="C"))
    path = tmp_path / "media.json"
    document = {"format_version": 1, "items": [first, bad_row, last]}
    path.write_text(json.dumps(document), encoding="utf-8")

    with pytest.raises(CorruptFileError):
        catalog = load(str(path))
    assert list(catalog) == [FILM]
    assert catalog.find_by_category("Драма") == []
