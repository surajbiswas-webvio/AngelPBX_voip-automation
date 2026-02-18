import pytest
import sys
from pathlib import Path
from playwright.sync_api import Page

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config.config import UI_URL, TEST_USERNAME, TEST_PASSWORD, PLAYWRIGHT_TIMEOUT

@pytest.fixture
def page(browser):
    """Fixture to provide a browser page for tests."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

def test_call_button(page: Page):
    page.goto(UI_URL, timeout=PLAYWRIGHT_TIMEOUT)

    page.fill("#username", TEST_USERNAME)
    page.fill("#password", TEST_PASSWORD)
    page.click("#login")

    page.fill("#dial_number", "1002")
    page.click("#call_button")

    page.wait_for_selector("text=Connected", timeout=PLAYWRIGHT_TIMEOUT)

    page.click("#hold_button")
    page.wait_for_selector("text=On Hold", timeout=PLAYWRIGHT_TIMEOUT)

    page.click("#unhold_button")
    page.wait_for_selector("text=Connected", timeout=PLAYWRIGHT_TIMEOUT)
