import pytest

ITEMS = ["Sauce Labs Backpack", "Sauce Labs Onesie"]


@pytest.fixture
def cart_with_items(inventory_page, cart_page):
    for name in ITEMS:
        inventory_page.add_to_cart(name)
    inventory_page.open_cart()
    return cart_page


@pytest.mark.smoke
def test_cart_shows_selected_products(cart_with_items):
    assert sorted(cart_with_items.item_names()) == sorted(ITEMS)


@pytest.mark.smoke
def test_complete_purchase(cart_with_items, checkout_page, users):
    cart_with_items.checkout()
    checkout_page.fill_details(**users["checkout_details"])
    checkout_page.continue_to_overview()

    message = checkout_page.finish()

    assert "Thank you for your order" in message


@pytest.mark.regression
def test_order_total_adds_up(cart_with_items, checkout_page, users):
    cart_with_items.checkout()
    checkout_page.fill_details(**users["checkout_details"])
    checkout_page.continue_to_overview()

    expected = round(checkout_page.subtotal() + checkout_page.tax(), 2)
    assert checkout_page.total() == pytest.approx(expected, abs=0.01)


@pytest.mark.negative
@pytest.mark.parametrize(
    "first, last, postal, error",
    [
        ("", "Senevirathna", "44000", "First Name is required"),
        ("Dilmi", "", "44000", "Last Name is required"),
        ("Dilmi", "Senevirathna", "", "Postal Code is required"),
    ],
    ids=["no_first_name", "no_last_name", "no_postal_code"],
)
def test_checkout_requires_all_details(cart_with_items, checkout_page, first, last, postal, error):
    cart_with_items.checkout()
    checkout_page.fill_details(first, last, postal)
    checkout_page.continue_to_overview()

    assert error in checkout_page.error_message()
