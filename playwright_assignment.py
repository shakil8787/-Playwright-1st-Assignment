from playwright.sync_api import sync_playwright


with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com")

        # fill()
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")

        # click()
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

        # all().first
        first_product = page.locator(".inventory_item_name").all()[0]
        print("\nFirst Product:", first_product.text_content())

        browser.close()

