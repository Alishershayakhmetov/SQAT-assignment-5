import logging

def test_valid_login(page):
    logging.info("Opening login page")
    page.goto("https://the-internet.herokuapp.com/login")

    logging.info("Entering valid credentials")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")

    logging.info("Verifying success message")
    message = page.locator("#flash").text_content()

    assert "You logged into a secure area!" in message

def test_invalid_password(page):
    logging.info("Opening login page")
    page.goto("https://the-internet.herokuapp.com/login")

    logging.info("Entering invalid password")
    page.fill("#username", "tomsmith")
    page.fill("#password", "wrongpassword")
    page.click("button[type='submit']")

    message = page.locator("#flash").text_content()
    logging.info("Validating error message")

    assert "Your password is invalid!" in message
