Feature: Cart subtotal and VAT
  Scenario: Empty cart
    Given a cart with "empty"
    Then the subtotal is 0
  Scenario: One item
    Given a cart with "one"
    Then the subtotal is 10
  Scenario: Multiple items
    Given a cart with "multiple"
    Then the subtotal is 22
  Scenario: No VAT
    Given a cart with "one"
    When VAT is 0 percent
    Then the total is 10
  Scenario: Standard VAT
    Given a cart with "one"
    When VAT is 20 percent
    Then the total is 12
