"""Модуль с классом Product — товар интернет-магазина."""


class Product:
    """Класс, описывающий товар интернет-магазина.

    Attributes:
        name: Название товара.
        description: Описание товара.
        price: Цена товара (с копейками).
        quantity: Количество товара в наличии, в штуках.
    """

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        """Инициализирует объект товара и сохраняет переданные параметры.

        Args:
            name: Название товара.
            description: Описание товара.
            price: Цена товара.
            quantity: Количество товара в наличии.
        """
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity
