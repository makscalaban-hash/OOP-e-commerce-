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

        Принимает только Product или его наследников.
        Также увеличивает класс-атрибут product_count на 1.
        """
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только объекты Product или его наследников")
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Геттер списка товаров в виде строки.

        Использует строковое представление каждого продукта (__str__).
        """
        result = ""
        for product in self.__products:
            result += f"{product}\n"
        return result

    def __str__(self) -> str:
        """Строковое представление категории.

        Количество продуктов — сумма quantity всех товаров на складе.
        """
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."
