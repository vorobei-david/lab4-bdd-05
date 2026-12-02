from main import line_total, cart_subtotal, with_vat
import pytest

def test_line(): assert line_total(10, 3) == 30
def test_zero_qty(): assert line_total(10, 0) == 0
def test_empty(): assert cart_subtotal([]) == 0
def test_one(): assert cart_subtotal([(5, 2)]) == 10
def test_multiple(): assert cart_subtotal([(5, 2), (3, 4)]) == 22
def test_zero_vat(): assert with_vat(100, 0) == 100
def test_default_vat(): assert with_vat(100) == pytest.approx(120)
