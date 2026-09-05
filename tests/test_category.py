"""Тесты для класса Category, включая приватный список и add_product."""

from src.category import Category
from src.product import Product


def test_category_init_saves_name_and_description(sample_products: list[Product]) -> None:
    """Проверяет, что при инициализации сохраняются name и description."""
    category = Category(
        name="Смартфоны",
        description="Смартфоны, аксессуары и другие гаджеты",
        products=sample_products,
    )

    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны, аксессуары и другие гаджеты"


def test_category_count_increments_on_each_new_category(sample_product: Product) -> None:
    """Проверяет, что счетчик количества категорий увеличивается при создании."""
    assert Category.category_count == 0

    Category("Категория 1", "Описание 1", [sample_product])
    assert Category.category_count == 1

    Category("Категория 2", "Описание 2", [sample_product])
    assert Category.category_count == 2


def test_product_count_increments_by_number_of_products(sample_products: list[Product]) -> None:
    """Проверяет, что счетчик количества товаров увеличивается на длину списка products."""
    assert Category.product_count == 0

    Category("Категория 1", "Описание 1", sample_products)
    assert Category.product_count == len(sample_products)

    Category("Категория 2", "Описание 2", [sample_products[0]])
    assert Category.product_count == len(sample_products) + 1


def test_counters_are_shared_across_all_category_instances(sample_product: Product) -> None:
    """Проверяет, что category_count и product_count общие для всех объектов класса."""
    first_category = Category("Категория 1", "Описание 1", [sample_product])
    second_category = Category("Категория 2", "Описание 2", [sample_product])

    assert first_category.category_count == second_category.category_count == 2
    assert first_category.product_count == second_category.product_count == 2


def test_add_product_appends_and_increments_counter(sample_product: Product) -> None:
    """add_product добавляет товар и увеличивает product_count на 1."""
    category = Category("Смартфоны", "Описание", [])
    assert Category.product_count == 0

    category.add_product(sample_product)
    assert Category.product_count == 1
    assert "Samsung Galaxy S23 Ultra" in category.products
    assert "180000.0 руб." in category.products
    assert "Остаток: 5 шт." in category.products


def test_add_product_returns_none(sample_product: Product) -> None:
    """Метод add_product ничего не возвращает."""
    category = Category("Cat", "Desc", [])
    result = category.add_product(sample_product)
    assert result is None


def test_products_getter_format(sample_products: list[Product]) -> None:
    """Геттер products возвращает строку строго по шаблону."""
    category = Category("Смартфоны", "Описание", sample_products)
    result = category.products

    assert isinstance(result, str)
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n" in result
    assert "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n" in result


def test_products_getter_empty() -> None:
    """Геттер products для пустой категории возвращает пустую строку."""
    category = Category("Пустая", "Нет товаров", [])
    assert category.products == ""
