"""Модуль загрузки категорий и товаров из JSON-файла (дополнительное задание).

Ожидаемый формат JSON-файла — список категорий, где у каждой категории
есть название, описание и список товаров:

[
    {
        "name": "Смартфоны",
        "description": "Смартфоны, смартфоны с чехлами и другие гаджеты",
        "products": [
            {
                "name": "Iphone 15",
                "description": "512GB, Gray space",
                "price": 210000.0,
                "quantity": 8
            }
        ]
    }
]
"""

import json
import os

from src.category import Category
from src.product import Product


def get_categories_from_json(file_path: str) -> list[Category]:
    """Читает JSON-файл и создает из его содержимого объекты Category и Product.

    Если файл не найден, пуст или содержит не список — возвращается пустой список,
    без выброса исключения.

    Args:
        file_path: Путь к JSON-файлу с категориями и товарами.

    Returns:
        Список объектов Category, заполненных товарами из файла.
    """
    if not os.path.exists(file_path):
        return []

    with open(file_path, encoding="utf-8") as file:
        try:
            raw_data = json.load(file)
        except json.JSONDecodeError:
            return []

    if not isinstance(raw_data, list) or not raw_data:
        return []

    categories = []
    for category_data in raw_data:
        products = [
            Product(
                name=product_data["name"],
                description=product_data["description"],
                price=product_data["price"],
                quantity=product_data["quantity"],
            )
            for product_data in category_data.get("products", [])
        ]
        category = Category(
            name=category_data["name"],
            description=category_data["description"],
            products=products,
        )
        categories.append(category)

    return categories
