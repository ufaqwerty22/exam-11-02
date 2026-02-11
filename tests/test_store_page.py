import time
from os import getenv

from playwright.sync_api import Page, expect
from pages.store_page import StorePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_store_page(page: Page):
    store_page = StorePage(page)
    product_page = ProductPage(page)
    cart_page = CartPage(page)
    store_page.open_site()
    store_page.get_categories_component().get_categories_by_name('Phones').click()
    time.sleep(2)
    store_page.get_categories_component().get_categories_by_name('Monitors').click()
    time.sleep(2)
    store_page.get_pagination_component().click_by_name('next')

    expect(store_page.get_catalog_component().get_product_by_name('MacBook air').wrapper).to_be_visible()

    store_page.get_catalog_component().get_product_by_name('MacBook air').get_name_of_product().click()
    time.sleep(2)
    expect(store_page.page).to_have_url(f'{store_page.url}/prod.html?idp_=11')

    product_page.click_add_to_cart()
    product_page.page.on("dialog", lambda dialog: dialog.accept())

    product_page.get_header_component().click_by_text('Cart')
    expect(cart_page.page).to_have_url(cart_page.url)

    cart_page.click_place_order()
    expect(cart_page.get_form()).to_be_visible()