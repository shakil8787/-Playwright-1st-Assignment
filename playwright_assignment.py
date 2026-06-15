from playwright.sync_api import sync_playwright
from time import sleep

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Open Website
    page.goto("https://www.saucedemo.com")

    # Login
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    # get_attribute()
    cart_link = page.locator(".shopping_cart_link")
    class_name = cart_link.get_attribute("class")
    print("Class Attribute:", class_name)

    # text_content()
    title = page.locator(".title").text_content()
    print("Page Title:", title)

    # all()
    inventory_items = page.locator(".inventory_item_name").all()

    print("\nProduct List:")
    for item in inventory_items:
        print(item.text_content())

    # all()[0] (First Product)
    first_product = page.locator(".inventory_item_name").all()[0]
    print("\nFirst Product:", first_product.text_content())

    # Place Order
    page.click("#add-to-cart-sauce-labs-backpack")
    page.click(".shopping_cart_link")

    sleep(2)

    page.click("#checkout")

    page.fill("#first-name", "Shakil")
    page.fill("#last-name", "Khan")
    page.fill("#postal-code", "6700")
    sleep(2)

    page.click("#continue")
    page.click("#finish")

    sleep(2)

    # Order confirmation
    complete_text = page.locator(".complete-header").text_content()
    print("\nOrder Status:", complete_text)

    page.click("#react-burger-menu-btn")
    page.click("#logout_sidebar_link")
    sleep(3)

    browser.close()