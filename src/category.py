"""Модуль с классом Category — категория товаров интернет-магазина."""

from src.product import Product


class Category:
    """Класс, описывающий категорию товаров интернет-магазина.

    Attributes:
        name: Название категории.
        description: Описание категории.
        products: Список товаров (объектов Product), относящихся к категории.

    Class Attributes:
        category_count: Общее количество созданных категорий.
        product_count: Общее количество товаров во всех категориях.
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """Инициализирует объект категории и обновляет атрибуты класса.

        Args:
            name: Название категории.
            description: Описание категории.
            products: Список товаров (объектов Product) данной категории.
        """
        self.name = name
        self.description = description
        self.products = products

        Category.category_count += 1
        Category.product_count += len(products)
