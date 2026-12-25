def is_adult(age):
    """Return True if age is 18 or more."""
    return age >= 18


def shipping_cost(total):
    """Return shipping cost in euros.

    Orders of 50 euros or more ship for free.
    """
    # Free shipping starts at exactly 50 euros (company rule).
    if total >= 50:
        return 0
    return 4.99


def final_price(price, discount_percent):
    """Return the price after a percent discount, rounded to 2 decimals."""
    return round(price * (1 - discount_percent / 100), 2)


def total_price(cart, prices):
    """Return the total price of a cart."""
    return sum(prices[item] * qty for item, qty in cart.items())


def late_fee(days):
    """Return the late fee in euros: 1 euro per day, at most 10 euros."""
    return min(days, 10)