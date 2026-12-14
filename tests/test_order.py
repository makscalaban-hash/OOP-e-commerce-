"""Тесты класса Order и общего абстрактного класса сущностей."""

import pytest

from src.base_entity import BaseEntity
from src.category import Category
from src.order import Order
from src.product import Product


def test_base_entity_is_abstract() -> None:
    with pytest.raises(TypeError):
        BaseEntity("Имя", "Описание")  # type: ignore[abstract]


def test_category_inherits_base_entity(sample_product: Product) -> None:
    category = Category("Категория", "Описание", [sample_product])
    assert isinstance(category, BaseEntity)
    assert str(category) == "Категория: 1 товаров"


def test_order_calculates_total_price(sample_product: Product) -> None:
    order = Order(sample_product, 3)
    assert order.product is sample_product
    assert order.quantity == 3
    assert order.total_price == 540000.0
    assert order.name == "Заказ: Samsung Galaxy S23 Ultra"
    assert isinstance(order, BaseEntity)


def test_order_string_representation(sample_product: Product) -> None:
    assert str(Order(sample_product, 2)) == (
        "Заказ: Samsung Galaxy S23 Ultra — 360000.0 руб."
    )


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True])
def test_order_rejects_invalid_quantity(sample_product: Product, quantity: int) -> None:
    with pytest.raises(ValueError):
        Order(sample_product, quantity)


def test_order_rejects_non_product() -> None:
    with pytest.raises(TypeError):
        Order("Не товар", 1)  # type: ignore[arg-type]


def test_category_add_product_updates_counter(sample_product: Product) -> None:
    category = Category("Категория", "Описание", [])
    category.add_product(sample_product)
    assert category.products == [sample_product]
    assert Category.product_count == 1


def test_category_add_product_rejects_invalid_object() -> None:
    category = Category("Категория", "Описание", [])
    with pytest.raises(TypeError):
        category.add_product("не товар")  # type: ignore[arg-type]
