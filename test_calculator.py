import pytest
from calculate import calculate_total

def test_no_discount():
  assert calculate_total([10, 20, 30]) == 60

def test_ten_percent_discount():
  assert calculate_total([100], discount=10) == 90

def test_empty_order_is_zero():
  assert calculate_total([]) == 0

def test_invalid_discount_raises():
  with pytest.raises(ValueError):
    calculate_total([10], discount=150)

def test_discount_does_not_apply_to_shipping():
  assert calculate_total([100], discount=10, shipping=5) == 95
