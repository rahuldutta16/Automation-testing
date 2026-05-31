import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser_context_args():
   return {"headless": False}

@pytest.fixture(scope="session")
def browser(browser_context_args):
   with sync_playwright() as p:
       browser = p.chromium.launch(**browser_context_args)
       yield browser
       browser.close()

@pytest.fixture
def page(browser):
   page = browser.new_page()
   yield page
   page.close()