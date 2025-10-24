"""Pytest configuration and fixtures."""

import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import Config


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--device",
        action="store",
        default=Config.DEFAULT_MOBILE_DEVICE,
        help="Mobile device to emulate (e.g., 'iPhone 12 Pro', 'Pixel 5')"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=Config.HEADLESS,
        help="Run browser in headless mode"
    )
    parser.addoption(
        "--base-url",
        action="store",
        default=Config.BASE_URL,
        help="Base URL for tests"
    )


@pytest.fixture(scope="session")
def device_name(request):
    """Get device name from command line."""
    return request.config.getoption("--device")


@pytest.fixture(scope="session")
def base_url(request):
    """Get base URL from command line."""
    return request.config.getoption("--base-url")


@pytest.fixture(scope="function")
def driver(request, device_name):
    """
    Create a Chrome WebDriver instance with mobile emulation.

    Args:
        request: Pytest request object
        device_name: Name of the mobile device to emulate

    Yields:
        WebDriver: Configured Chrome WebDriver instance
    """
    # Setup Chrome options
    chrome_options = Options()

    # Add mobile emulation
    mobile_options = Config.get_chrome_mobile_options(device_name)
    chrome_options.add_experimental_option("mobileEmulation", mobile_options["mobileEmulation"])

    # Add additional Chrome options
    if request.config.getoption("--headless"):
        chrome_options.add_argument("--headless=new")

    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")

    # Initialize driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Set timeouts
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)

    # Maximize window (will be in mobile view due to emulation)
    driver.maximize_window()

    yield driver

    # Teardown - take screenshot on failure
    if request.node.rep_call.failed and Config.SCREENSHOT_ON_FAILURE:
        take_screenshot(driver, request.node.nodeid)

    driver.quit()


def take_screenshot(driver, test_name: str):
    """
    Take a screenshot and save it to the screenshots directory.

    Args:
        driver: WebDriver instance
        test_name: Name of the test for the screenshot filename
    """
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)

    # Clean test name for filename
    clean_name = test_name.replace("/", "_").replace("::", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{Config.SCREENSHOT_DIR}/{clean_name}_{timestamp}.png"

    try:
        driver.save_screenshot(filename)
        print(f"\nScreenshot saved: {filename}")
    except Exception as e:
        print(f"\nFailed to take screenshot: {e}")


@pytest.fixture(scope="function")
def mobile_driver(driver):
    """Alias for driver fixture to make it clear it's mobile."""
    return driver

