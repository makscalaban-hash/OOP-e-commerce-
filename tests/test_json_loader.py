"""Тесты для дополнительного задания — загрузки категорий из JSON-файла."""

import json
from pathlib import Path

from src.category import Category
from src.json_loader import get_categories_from_json
from src.product import Product


def test_get_categories_from_json_returns_categories(tmp_path: Path) -> None:
    """Проверяет, что функция создает объекты Category и Product из корректного JSON."""
    data = [
        {
            "name": "Смартфоны",
            "description": "Описание категории",
            "products": [
                {
                    "name": "Iphone 15",
                    "description": "512GB, Gray space",
                    "price": 210000.0,
                    "quantity": 8,
                }
            ],
        }
    ]
    file_path = tmp_path / "products.json"
    file_path.write_text(json.dumps(data), encoding="utf-8")

    categories = get_categories_from_json(str(file_path))

    assert len(categories) == 1
    assert isinstance(categories[0], Category)
    assert categories[0].name == "Смартфоны"
    assert len(categories[0].products) == 1
    assert isinstance(categories[0].products[0], Product)
    assert categories[0].products[0].name == "Iphone 15"


def test_get_categories_from_json_missing_file_returns_empty_list() -> None:
    """Проверяет, что при отсутствии файла возвращается пустой список."""
    assert get_categories_from_json("no_such_file.json") == []


def test_get_categories_from_json_empty_file_returns_empty_list(tmp_path: Path) -> None:
    """Проверяет, что при пустом файле возвращается пустой список."""
    file_path = tmp_path / "empty.json"
    file_path.write_text("", encoding="utf-8")

    assert get_categories_from_json(str(file_path)) == []


def test_get_categories_from_json_not_a_list_returns_empty_list(tmp_path: Path) -> None:
    """Проверяет, что при содержимом не в виде списка возвращается пустой список."""
    file_path = tmp_path / "not_a_list.json"
    file_path.write_text(json.dumps({"name": "test"}), encoding="utf-8")

    assert get_categories_from_json(str(file_path)) == []
