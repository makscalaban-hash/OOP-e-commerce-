"""Тесты наследников Product, ограничений __add__ и add_product (урок 4)."""

import pytest

from src.category import Category
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


@pytest.fixture(autouse=True)
def reset_counters() -> None:
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def smartphone() -> Smartphone:
    return Smartphone(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8,
        98.2,
        "15",
        512,
        "Gray space",
    )


@pytest.fixture
def grass() -> LawnGrass:
    return LawnGrass(
        "Газонная трава",
        "Элитная трава",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )


def test_smartphone_init(smartphone: Smartphone) -> None:
    assert smartphone.name == "Iphone 15"
    assert smartphone.price == 210000.0
    assert smartphone.quantity == 8
    assert smartphone.efficiency == 98.2
    assert smartphone.model == "15"
    assert smartphone.memory == 512
    assert smartphone.color == "Gray space"
    assert isinstance(smartphone, Product)


def test_lawn_grass_init(grass: LawnGrass) -> None:
    assert grass.name == "Газонная трава"
    assert grass.price == 500.0
    assert grass.quantity == 20
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    assert grass.color == "Зеленый"
    assert isinstance(grass, Product)


def test_add_same_class_smartphones(smartphone: Smartphone) -> None:
    other = Smartphone("S23", "d", 180000.0, 5, 95.5, "S23", 256, "Серый")
    assert smartphone + other == 210000.0 * 8 + 180000.0 * 5


def test_add_same_class_grass(grass: LawnGrass) -> None:
    other = LawnGrass("Трава 2", "d", 450.0, 15, "США", "5 дней", "Темно-зеленый")
    assert grass + other == 500.0 * 20 + 450.0 * 15


def test_add_different_classes_raises(smartphone: Smartphone, grass: LawnGrass) -> None:
    with pytest.raises(TypeError):
        _ = smartphone + grass


def test_add_product_accepts_smartphone(smartphone: Smartphone) -> None:
    category = Category("Смартфоны", "desc", [])
    category.add_product(smartphone)
    assert Category.product_count == 1
    assert "Iphone 15" in category.products


def test_add_product_accepts_grass(grass: LawnGrass) -> None:
    category = Category("Трава", "desc", [])
    category.add_product(grass)
    assert Category.product_count == 1


def test_add_product_rejects_non_product() -> None:
    category = Category("Cat", "desc", [])
    with pytest.raises(TypeError):
        category.add_product("Not a product")  # type: ignore[arg-type]
