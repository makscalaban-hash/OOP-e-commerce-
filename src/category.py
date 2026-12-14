"""Модуль с классом Category — категория товаров интернет-магазина."""

from src.base_entity import BaseEntity
from src.exceptions import ZeroQuantityError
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
        """Добавляет товар и обновляет общий счетчик.

        Товар с нулевым количеством не добавляется: выводится сообщение об ошибке.
        При успешном добавлении выводится сообщение об этом, а при любом исходе —
        сообщение о завершении обработки.
        """
        try:
            if not isinstance(product, Product):
                raise TypeError("В категорию можно добавлять только объекты Product.")
            if product.quantity == 0:
                raise ZeroQuantityError()
        except ZeroQuantityError as error:
            print(error)
        else:
            self.products.append(product)
            Category.product_count += 1
            print("Товар успешно добавлен")
        finally:
            print("Обработка добавления товара завершена")

    def middle_price(self) -> float:
        """Возвращает средний ценник товаров категории (0, если товаров нет)."""
        try:
            return sum(product.price for product in self.products) / len(self.products)
        except ZeroDivisionError:
            return 0
