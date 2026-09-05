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


def test_price_getter() -> None:
    """Геттер price возвращает значение приватной цены."""
    product = Product("Phone", "Desc", 15000.0, 2)
    assert product.price == 15000.0


def test_price_setter_positive() -> None:
    """Сеттер обновляет цену при положительном значении."""
    product = Product("Phone", "Desc", 15000.0, 2)
    product.price = 20000.0
    assert product.price == 20000.0


def test_price_setter_zero(capsys) -> None:
    """При нулевой цене выводится сообщение, значение не меняется."""
    product = Product("Phone", "Desc", 15000.0, 2)
    product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 15000.0


def test_price_setter_negative(capsys) -> None:
    """При отрицательной цене выводится сообщение, значение не меняется."""
    product = Product("Phone", "Desc", 15000.0, 2)
    product.price = -50
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 15000.0


def test_new_product_from_dict() -> None:
    """Класс-метод new_product создаёт Product из словаря."""
    data = {
        "name": "Xiaomi Redmi Note 11",
        "description": "1024GB, Синий",
        "price": 31000.0,
        "quantity": 14,
    }
    product = Product.new_product(data)
    assert isinstance(product, Product)
    assert product.name == "Xiaomi Redmi Note 11"
    assert product.description == "1024GB, Синий"
    assert product.price == 31000.0
    assert product.quantity == 14
