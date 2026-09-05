# Ядро интернет-магазина

Учебный проект: ядро интернет-магазина на основе ООП-подхода.

## Реализованный функционал

### Урок 1
- Классы `Product` и `Category`
- Инициализация с сохранением всех параметров
- Атрибуты класса `Category.category_count` и `Category.product_count`
- Загрузка из JSON (`src/json_loader.py`)

### Урок 2
- Приватный атрибут `__products` в `Category`
- Метод `add_product()` — добавление товара + увеличение `product_count`
- Геттер `@property products` — строка формата  
  `"Название, X руб. Остаток: X шт.\n"`
- Класс-метод `Product.new_product(dict)` — создание товара из словаря
- Приватный атрибут `__price` в `Product`
- Геттер и сеттер `price` с проверкой на положительное значение

## Установка

```bash
poetry install
```

## Запуск

```bash
python main.py
```

## Тесты и покрытие

```bash
poetry run pytest -v
poetry run pytest --cov=src --cov-report=term-missing
poetry run pytest --cov=src --cov-report=html
```

HTML-отчёт покрытия: `htmlcov/index.html`

## Линтеры

```bash
poetry run flake8 src/ tests/
poetry run isort --check-only --diff src/ tests/
poetry run mypy src/
```
### Урок 4
- Классы-наследники `Smartphone` и `LawnGrass` от `Product`
- Ограничение сложения: складывать можно только товары одного класса (`type()`), иначе `TypeError`
- Ограничение `add_product`: принимаются только `Product` и его наследники (`isinstance`), иначе `TypeError`
