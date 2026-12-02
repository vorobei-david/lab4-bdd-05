def line_total(price: float, qty: int) -> float:
    return price * qty

def cart_subtotal(lines: list[tuple[float, int]]) -> float:
    return sum(line_total(price, qty) for price, qty in lines)

def with_vat(subtotal: float, vat_percent: float = 20.0) -> float:
    return subtotal * (1 + vat_percent / 100)
