def calculate_total(prices, discount=0, shipping=0):
  if not 0 <= discount <= 100:
    raise ValueError("discount must be between 0 and 100")
  subtotal = sum(prices)
  return round(subtotal * (1 - discount / 100) + shipping, 2)
