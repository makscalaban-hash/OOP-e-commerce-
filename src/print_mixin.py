"""Миксин для вывода информации о создании объекта."""

from typing import Any


class PrintMixin:
    """Печатает представление объекта после его инициализации."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        print(repr(self))
