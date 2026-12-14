"""Абстрактный базовый класс для товаров интернет-магазина."""

from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Общая реализация атрибутов любого товара."""

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает пользовательское представление товара."""
        raise NotImplementedError
