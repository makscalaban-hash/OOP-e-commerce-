"""Модуль с классом Category — категория товаров интернет-магазина."""

from __future__ import annotations

from src.product import Product


class Category:
    """Класс, описывающий категорию товаров интернет-магазина.

    Attributes:
        name: Название категории.
        description: Описание категории.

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
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product: Product) -> None:
        """Добавляет продукт в приватный список товаров категории.

        Также увеличивает класс-атрибут product_count на 1.
        """
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Геттер списка товаров в виде строки.

        Каждый товар формируется строго по шаблону:
        \"Название продукта, X руб. Остаток: X шт.\\n\"
        """
        result = ""
        for product in self.__products:
            result += (
                f"{product.name}, {product.price} руб. "
                f"Остаток: {product.quantity} шт.\n"
            )
        return result
