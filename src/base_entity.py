"""Абстрактный базовый класс для сущностей магазина."""

from abc import ABC, abstractmethod


class BaseEntity(ABC):
    """Общие поля сущностей, имеющих название и описание."""

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает строковое представление сущности."""
        raise NotImplementedError
