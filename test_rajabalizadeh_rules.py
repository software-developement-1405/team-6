from rajabalizadeh_rules import is_adult, shipping_cost, final_price, total_price
def test_shipping_cost():
    assert shipping_cost(30) == 4.99

def test_is_adult():
    assert is_adult(30) is True #normal case
    assert is_adult(18) is True #boundary case
    assert is_adult(17) is False #boundary case
    assert not is_adult(0) #sepcail case

def test_cart_membership():
    cart = {"pen":2, "book":1}
    assert "pen" in cart
    assert "book" in cart
    assert "milk" not in cart

