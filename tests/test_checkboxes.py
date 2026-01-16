import logging

def test_checkbox_selection(page):
    logging.info("Opening checkboxes page")
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkbox = page.locator("input[type='checkbox']").first
    checkbox.check()

    logging.info("Refreshing page")
    page.reload()

    assert not checkbox.is_checked()
