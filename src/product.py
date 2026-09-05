"""Модуль с классом Product — товар интернет-магазина."""

from __future__ import annotations

from typing import Any


class Product:
    """Класс, описывающий товар интернет-магазина.

    Attributes:
        name: Название товара.
        description: Описание товара.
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
        self.__price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, product_data: dict[str, Any]) -> Product:
        """Создаёт объект Product из словаря с параметрами товара.

        Args:
            product_data: Словарь с ключами name, description, price, quantity.

        Returns:
            Новый экземпляр класса Product.
        """
        return cls(
            name=product_data["name"],
            description=product_data["description"],
            price=product_data["price"],
            quantity=product_data["quantity"],
        )

    @property
    def price(self) -> float:
        """Геттер приватного атрибута цены."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Сеттер цены с проверкой на положительное значение.

        Если новая цена <= 0, значение не обновляется,
        в консоль выводится сообщение об ошибке.
        """
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        self.__price = new_price

    def __str__(self) -> str:
        """Строковое представление товара."""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: object) -> float:
        """Сумма стоимостей товаров на складе (цена × количество).

        Складывать можно только объекты одного и того же класса.
        При попытке сложить разные классы — TypeError.
        """
        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")
        other_product = other  # type: ignore[assignment]
        return self.price * self.quantity + other_product.price * other_product.quantity
