"""Модуль с классом Category — категория товаров интернет-магазина."""

from src.base_entity import BaseEntity
from src.product import Product


class Category(BaseEntity):
    """Категория товаров интернет-магазина."""

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        super().__init__(name, description)
        self.products = products
        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        return f"{self.name}: {len(self.products)} товаров"

    def add_product(self, product: Product) -> None:
        """Добавляет товар и обновляет общий счетчик."""
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавлять только объекты Product.")
        self.products.append(product)
        Category.product_count += 1
