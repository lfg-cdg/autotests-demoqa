import pytest
from playwright.sync_api import sync_playwright

# пока что без Page Object Model — слишком сложно для начала
# TODO: рефакторинг когда буду понимать лучше

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()
