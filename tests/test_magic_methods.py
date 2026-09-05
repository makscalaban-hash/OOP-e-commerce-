"""Тесты магических методов __str__ и __add__ (урок 3)."""

from src.category import Category
from src.product import Product


def test_product_str() -> None:
    """__str__ Product возвращает строку по шаблону."""
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    assert str(product) == "Iphone 15, 210000.0 руб. Остаток: 8 шт."


def test_category_str_sums_quantities() -> None:
    """__str__ Category считает сумму quantity всех товаров."""
    p1 = Product("A", "d", 100.0, 5)
    p2 = Product("B", "d", 200.0, 10)
    category = Category("Смартфоны", "Описание", [p1, p2])
    assert str(category) == "Смартфоны, количество продуктов: 15 шт."


def test_category_str_empty() -> None:
    """Пустая категория — 0 шт."""
    category = Category("Пустая", "Нет товаров", [])
    assert str(category) == "Пустая, количество продуктов: 0 шт."


def test_product_add() -> None:
    """__add__ возвращает сумму (цена × количество) двух товаров."""
    a = Product("A", "d", 100.0, 10)
    b = Product("B", "d", 200.0, 2)
    assert a + b == 1400.0


def test_product_add_order_independent() -> None:
    """Сложение коммутативно."""
    a = Product("A", "d", 50.0, 4)
    b = Product("B", "d", 25.0, 2)
    assert a + b == b + a == 250.0


def test_products_getter_uses_str() -> None:
    """Геттер products использует __str__ продукта."""
    p1 = Product("Phone", "d", 1000.0, 3)
    category = Category("Cat", "d", [p1])
    assert category.products == "Phone, 1000.0 руб. Остаток: 3 шт.\n"
