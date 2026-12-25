from cart import is_empty

def test_is_empty_multiple_item():
    assert is_empty ({"pen":2, "book":3}) is False