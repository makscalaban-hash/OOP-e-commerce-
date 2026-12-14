"""Тесты для класса Category, включая подсчет категорий и товаров."""

from src.category import Category
from src.product import Product


def test_category_init_saves_all_attributes(sample_products: list[Product]) -> None:
    """Проверяет, что при инициализации категории все параметры сохраняются."""
    category = Category(
        name="Смартфоны",
        description="Смартфоны, аксессуары и другие гаджеты",
        products=sample_products,
    )

    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны, аксессуары и другие гаджеты"
    assert category.products == sample_products


def test_category_products_is_list_of_product_objects(
    sample_products: list[Product],
) -> None:
    """Проверяет, что список товаров категории состоит из объектов Product."""
    category = Category("Смартфоны", "Описание", sample_products)

    assert isinstance(category.products, list)
    assert all(isinstance(product, Product) for product in category.products)


def test_category_count_increments_on_each_new_category(
    sample_product: Product,
) -> None:
    """Проверяет, что счетчик количества категорий увеличивается при создании."""
    assert Category.category_count == 0

    Category("Категория 1", "Описание 1", [sample_product])
    assert Category.category_count == 1

    Category("Категория 2", "Описание 2", [sample_product])
    assert Category.category_count == 2


def test_product_count_increments_by_number_of_products(
    sample_products: list[Product],
) -> None:
    """Проверяет, что счетчик количества товаров увеличивается на длину списка products."""
    assert Category.product_count == 0

    Category("Категория 1", "Описание 1", sample_products)
    assert Category.product_count == len(sample_products)

    Category("Категория 2", "Описание 2", [sample_products[0]])
    assert Category.product_count == len(sample_products) + 1


def test_counters_are_shared_across_all_category_instances(
    sample_product: Product,
) -> None:
    """Проверяет, что category_count и product_count общие для всех объектов класса."""
    first_category = Category("Категория 1", "Описание 1", [sample_product])
    second_category = Category("Категория 2", "Описание 2", [sample_product])

    assert first_category.category_count == second_category.category_count == 2
    assert first_category.product_count == second_category.product_count == 2
