"""Класс LawnGrass — наследник Product."""

from __future__ import annotations

from src.product import Product


class LawnGrass(Product):
    """Газонная трава: расширяет Product страной, сроком прорастания и цветом."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
