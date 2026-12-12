"""Day 5 · Bug hunt

We planted 3 bugs in 3 copies of the cart. Write tests here, using the `Cart` fixture,
that pass on the real cart (cart.py) but fail on each buggy copy.

Read the rules at the top of cart.py, then test them, including the edges.
Run `python quest.py 5` to see which bugs you've caught.
"""
import pytest  # noqa: F401


def test_add_one_item(Cart):
    cart = Cart()
    cart.add("notebook", 120)
    assert cart.subtotal() == 120


# TODO 5.1 · Write a test that would catch a cart that forgets quantities.
def test_cart_that_forgets(Cart):
    cart=Cart()
    cart.add("notebook", 120, 2)
    cart.add("pen", 10, 5)
    assert cart.subtotal()==290

# TODO 5.2 · Write a test right at the free-shipping line.
@pytest.mark.parametrize("items, expected_shipping", [([("notebook", 120, 3), ("pen", 10, 5), ("backpack", 100, 2)], 0), ([("notebook", 120, 3), ("pen", 10, 4), ("backpack", 100, 1)], 0)])
def test_free_shipping(Cart, items, expected_shipping):
    cart=Cart()
    for item in items:
        cart.add(item[0], item[1], item[2])
    assert cart.shipping()==expected_shipping

 # TODO 5.3 · Write a test for using the coupon twice.
def test_coupon_twice(Cart):
    cart=Cart()
    cart.add("notebook", 120, 3)
    cart.add("pen", 10, 5)
    cart.add("backpack", 100, 2)
    cart.apply_coupon("SAVE10")
    with pytest.raises(ValueError):
        cart.apply_coupon("SAVE10")


