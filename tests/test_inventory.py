import pytest

PRODUCT_COUNT = 6


@pytest.mark.smoke
def test_all_products_are_listed(inventory_page):
    assert len(inventory_page.product_names()) == PRODUCT_COUNT


@pytest.mark.regression
def test_sort_price_low_to_high(inventory_page):
    inventory_page.sort_by("lohi")

    prices = inventory_page.product_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_sort_price_high_to_low(inventory_page):
    inventory_page.sort_by("hilo")

    prices = inventory_page.product_prices()
    assert prices == sorted(prices, reverse=True)


@pytest.mark.regression
def test_sort_name_z_to_a(inventory_page):
    inventory_page.sort_by("za")

    names = inventory_page.product_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.regression
def test_cart_badge_tracks_adds_and_removes(inventory_page):
    assert inventory_page.cart_count() == 0

    inventory_page.add_to_cart("Sauce Labs Backpack")
    inventory_page.add_to_cart("Sauce Labs Bike Light")
    assert inventory_page.cart_count() == 2

    inventory_page.remove_from_cart("Sauce Labs Backpack")
    assert inventory_page.cart_count() == 1
