# Задача 5: Корзина: сумма и НДС

**Студент:** Воробей Д.А.

Реализуйте:

```python
# main.py
def line_total(price: float, qty: int) -> float:
    ...

def cart_subtotal(lines: list[tuple[float, int]]) -> float:
    ...

def with_vat(subtotal: float, vat_percent: float = 20.0) -> float:
    ...
```

BDD: пустая корзина, одна позиция, несколько позиций, НДС 0 % и 20 %.

## Запуск
`python -m pip install -r requirements.txt`

`python -m pytest -q`

`python -m behave`

## Red–Green–Refactor
Red: тесты запущены на заглушках (см. evidence/red.txt). Green: реализованы формулы. Итоговый код использует line_total в cart_subtotal вместо дублирования умножения. НДС рассчитывается без округления, поскольку методичка не задаёт правила округления.

## Локальная проверка
См. [фактический вывод тестов](evidence/tests.txt).
