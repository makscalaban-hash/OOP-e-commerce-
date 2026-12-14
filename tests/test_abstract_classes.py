"""Тесты абстрактных классов, миксина и специализированных товаров."""

import pytest

from src.base_product import BaseProduct
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


def test_base_product_is_abstract() -> None:
    with pytest.raises(TypeError):
        BaseProduct("Товар", "Описание", 100.0, 1)  # type: ignore[abstract]


def test_product_inherits_base_product(sample_product: Product) -> None:
    assert isinstance(sample_product, BaseProduct)
    assert sample_product.name == "Samsung Galaxy S23 Ultra"


def test_product_mixin_prints_constructor_representation(
    capsys: pytest.CaptureFixture[str],
) -> None:
    product = Product("Продукт1", "Описание продукта", 1200, 10)
    captured = capsys.readouterr()
    assert captured.out.strip() == (
        "Product('Продукт1', 'Описание продукта', 1200, 10)"
    )
    assert repr(product) == "Product('Продукт1', 'Описание продукта', 1200, 10)"


def test_product_str(sample_product: Product) -> None:
    assert str(sample_product) == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    )


def test_smartphone_inherits_only_product() -> None:
    phone = Smartphone("iPhone", "Описание", 100000.0, 3, 95.5, "15 Pro", 256, "black")
    assert type(phone).__bases__ == (Product,)
    assert phone.model == "15 Pro"
    assert phone.memory == 256
    assert phone.efficiency == 95.5
    assert phone.color == "black"


def test_lawn_grass_inherits_only_product() -> None:
    grass = LawnGrass("Газон", "Описание", 500.0, 20, "Россия", "10 дней", "зелёный")
    assert type(grass).__bases__ == (Product,)
    assert grass.country == "Россия"
    assert grass.germination_period == "10 дней"
    assert grass.color == "зелёный"
