"""Итератор по товарам категории (дополнительное задание)."""

from __future__ import annotations

from typing import Iterator

from src.category import Category
from src.product import Product


class CategoryIterator:
    """Позволяет перебирать товары категории в цикле for."""

    def __init__(self, category: Category) -> None:
        self._category = category
        # Доступ к приватному списку через name mangling
        self._products: list[Product] = category._Category__products
        self._index = 0

    def __iter__(self) -> CategoryIterator:
        self._index = 0
        return self

    def __next__(self) -> Product:
        if self._index >= len(self._products):
            raise StopIteration
        product = self._products[self._index]
        self._index += 1
        return product
