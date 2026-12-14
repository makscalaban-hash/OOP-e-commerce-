"""Пользовательские исключения интернет-магазина."""


class ZeroQuantityError(ValueError):
    """Товар с нулевым количеством не может быть добавлен."""

    DEFAULT_MESSAGE = "Товар с нулевым количеством не может быть добавлен"

    def __init__(self, message: str = DEFAULT_MESSAGE) -> None:
        super().__init__(message)
