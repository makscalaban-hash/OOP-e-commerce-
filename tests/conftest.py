"""Общие фикстуры для тестов."""

import pytest

from src.category import Category
from src.product import Product


@pytest.fixture(autouse=True)
def reset_category_counters() -> None:
    """Сбрасывает счетчики класса Category перед каждым тестом.

    Это нужно, так как category_count и product_count — атрибуты класса
    и без сброса накапливались бы между тестами, нарушая их независимость.
    """
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def sample_product() -> Product:
    """Возвращает один готовый объект Product для использования в тестах."""
    return Product(
        name="Samsung Galaxy S23 Ultra",
        description="256GB, Серый цвет",
        price=180000.0,
        quantity=5,
    )


@pytest.fixture
def sample_products() -> list[Product]:
    """Возвращает список из двух готовых объектов Product для тестов."""
    return [
        Product(
            name="Samsung Galaxy S23 Ultra",
            description="256GB, Серый цвет",
            price=180000.0,
            quantity=5,
        ),
        Product(
            name="Iphone 15",
            description="512GB, Gray space",
            price=210000.0,
            quantity=8,
        ),
    ]
