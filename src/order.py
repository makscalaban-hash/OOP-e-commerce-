"""Модуль заказа одного товара."""

from src.base_entity import BaseEntity
from src.exceptions import ZeroQuantityError
from src.product import Product


class Order(BaseEntity):
    """Заказ, содержащий один вид товара и его количество."""

    def __init__(self, product: Product, quantity: int) -> None:
        try:
            if not isinstance(product, Product):
                raise TypeError("Заказ может содержать только один объект Product.")
            if quantity == 0 or product.quantity == 0:
                raise ZeroQuantityError()
            if (
                not isinstance(quantity, int)
                or isinstance(quantity, bool)
                or quantity < 0
            ):
                raise ValueError(
                    "Количество товара в заказе должно быть положительным целым числом."
                )
        except ZeroQuantityError as error:
            print(error)
            raise
        else:
            self.product = product
            self.quantity = quantity
            self.total_price = product.price * quantity
            super().__init__(
                name=f"Заказ: {product.name}",
                description=f"{quantity} шт. товара «{product.name}»",
            )
            print("Товар успешно добавлен в заказ")
        finally:
            print("Обработка добавления товара завершена")

    def __str__(self) -> str:
        return f"{self.name} — {self.total_price} руб."
