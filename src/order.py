"""Модуль заказа одного товара."""

from src.base_entity import BaseEntity
from src.product import Product


class Order(BaseEntity):
    """Заказ, содержащий один вид товара и его количество."""

    def __init__(self, product: Product, quantity: int) -> None:
        if not isinstance(product, Product):
            raise TypeError("Заказ может содержать только один объект Product.")
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError(
                "Количество товара в заказе должно быть положительным целым числом."
            )

        self.product = product
        self.quantity = quantity
        self.total_price = product.price * quantity
        super().__init__(
            name=f"Заказ: {product.name}",
            description=f"{quantity} шт. товара «{product.name}»",
        )

    def __str__(self) -> str:
        return f"{self.name} — {self.total_price} руб."
