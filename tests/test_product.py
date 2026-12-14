"""Тесты для класса Product."""

from src.product import Product


def test_product_init_saves_all_attributes() -> None:
    """Проверяет, что при инициализации все переданные параметры сохраняются."""
    product = Product(
        name="Samsung Galaxy S23 Ultra",
        description="256GB, Серый цвет",
        price=180000.0,
        quantity=5,
    )

    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_product_attributes_are_independent_between_instances() -> None:
    """Проверяет, что атрибуты разных объектов Product не пересекаются."""
    first_product = Product("Товар 1", "Описание 1", 100.0, 1)
    second_product = Product("Товар 2", "Описание 2", 200.0, 2)

    assert first_product.name != second_product.name
    assert first_product.price != second_product.price
    assert first_product.quantity != second_product.quantity
