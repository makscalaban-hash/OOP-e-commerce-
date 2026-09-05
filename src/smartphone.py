"""Класс Smartphone — наследник Product."""

from __future__ import annotations

from src.product import Product


class Smartphone(Product):
    """Смартфон: расширяет Product производительностью, моделью, памятью и цветом."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
