"""Тесты обработки исключений: нулевое количество и средний ценник."""

import pytest

from src.category import Category
from src.exceptions import ZeroQuantityError
from src.order import Order
from src.product import Product

ZERO_MESSAGE = "Товар с нулевым количеством не может быть добавлен"


def test_product_zero_quantity_raises_value_error() -> None:
    with pytest.raises(ValueError, match=ZERO_MESSAGE):
        Product("Бракованный товар", "Описание", 100.0, 0)


def test_product_zero_quantity_prints_nothing(
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(ValueError):
        Product("Бракованный товар", "Описание", 100.0, 0)
    assert capsys.readouterr().out == ""


def test_product_nonzero_quantity_is_created(sample_product: Product) -> None:
    assert sample_product.quantity == 5


def test_middle_price_of_category(sample_products: list[Product]) -> None:
    category = Category("Смартфоны", "Описание", sample_products)
    assert category.middle_price() == (180000.0 + 210000.0) / 2


def test_middle_price_uses_only_prices(sample_product: Product) -> None:
    category = Category("Категория", "Описание", [sample_product])
    assert category.middle_price() == 180000.0


def test_middle_price_of_empty_category_is_zero() -> None:
    assert Category("Пустая", "Без товаров", []).middle_price() == 0


def test_zero_quantity_error_default_message() -> None:
    assert str(ZeroQuantityError()) == ZERO_MESSAGE
    assert issubclass(ZeroQuantityError, ValueError)


def test_zero_quantity_error_custom_message() -> None:
    assert str(ZeroQuantityError("своё сообщение")) == "своё сообщение"


def test_category_add_product_success_messages(
    sample_product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    category = Category("Категория", "Описание", [])
    capsys.readouterr()

    category.add_product(sample_product)

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == [
        "Товар успешно добавлен",
        "Обработка добавления товара завершена",
    ]
    assert category.products == [sample_product]
    assert Category.product_count == 1


def test_category_add_product_zero_quantity(
    sample_product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    category = Category("Категория", "Описание", [])
    sample_product.quantity = 0
    capsys.readouterr()

    category.add_product(sample_product)

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == [ZERO_MESSAGE, "Обработка добавления товара завершена"]
    assert category.products == []
    assert Category.product_count == 0


def test_category_add_invalid_object_still_reports_finish(
    capsys: pytest.CaptureFixture[str],
) -> None:
    category = Category("Категория", "Описание", [])
    capsys.readouterr()

    with pytest.raises(TypeError):
        category.add_product("не товар")  # type: ignore[arg-type]

    assert capsys.readouterr().out.strip() == "Обработка добавления товара завершена"


def test_order_success_messages(
    sample_product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    capsys.readouterr()

    Order(sample_product, 2)

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == [
        "Товар успешно добавлен в заказ",
        "Обработка добавления товара завершена",
    ]


def test_order_zero_quantity_product(
    sample_product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    sample_product.quantity = 0
    capsys.readouterr()

    with pytest.raises(ZeroQuantityError, match=ZERO_MESSAGE):
        Order(sample_product, 1)

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == [ZERO_MESSAGE, "Обработка добавления товара завершена"]


def test_order_zero_ordered_quantity(sample_product: Product) -> None:
    with pytest.raises(ZeroQuantityError):
        Order(sample_product, 0)
