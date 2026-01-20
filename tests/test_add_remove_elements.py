import logging

BASE_URL = "https://the-internet.herokuapp.com"


def test_add_element_creates_delete_button(page):
    logging.info("Opening Add/Remove Elements page")
    page.goto(f"{BASE_URL}/add_remove_elements/")

    logging.info("Clicking 'Add Element' button")
    page.click("button:has-text('Add Element')")

    logging.info("Verifying a 'Delete' button appears")
    delete_btn = page.locator("button:has-text('Delete')")
    assert delete_btn.count() == 1


def test_delete_button_removes_element(page):
    logging.info("Opening Add/Remove Elements page")
    page.goto(f"{BASE_URL}/add_remove_elements/")

    logging.info("Adding 2 elements")
    add_btn = page.locator("button:has-text('Add Element')")
    add_btn.click()
    add_btn.click()

    delete_btns = page.locator("button:has-text('Delete')")
    assert delete_btns.count() == 2

    logging.info("Deleting one element")
    delete_btns.first.click()

    logging.info("Verifying only 1 'Delete' button remains")
    assert delete_btns.count() == 1
