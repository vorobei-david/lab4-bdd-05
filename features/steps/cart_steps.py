from behave import given, when, then
from main import cart_subtotal, with_vat
from math import isclose

@given('a cart with "{kind}"')
def cart(context, kind):
    context.lines = {'empty': [], 'one': [(5, 2)], 'multiple': [(5, 2), (3, 4)]}[kind]

@then('the subtotal is {expected:d}')
def subtotal(context, expected):
    assert isclose(cart_subtotal(context.lines), expected)

@when('VAT is {rate:d} percent')
def vat(context, rate):
    context.total = with_vat(cart_subtotal(context.lines), rate)

@then('the total is {expected:d}')
def total(context, expected):
    assert isclose(context.total, expected)
