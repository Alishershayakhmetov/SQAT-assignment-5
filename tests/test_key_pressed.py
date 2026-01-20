import logging
from playwright.sync_api import expect

BASE_URL = "https://the-internet.herokuapp.com"


def test_key_presses_shows_enter(page):
    logging.info("Opening Key Presses page")
    page.goto(f"{BASE_URL}/key_presses")

    logging.info("Focusing input and pressing ENTER")
    page.click("#target")
    page.keyboard.press("Enter")

    logging.info("Verifying result shows ENTER")
    expect(page.locator("#result")).to_contain_text("ENTER")


def test_key_presses_shows_a(page):
    logging.info("Opening Key Presses page")
    page.goto(f"{BASE_URL}/key_presses")

    logging.info("Focusing input and pressing 'A'")
    page.click("#target")
    page.keyboard.press("A")

    logging.info("Verifying result shows A")
    expect(page.locator("#result")).to_contain_text("A")
