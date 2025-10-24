"""Base page object class."""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config import Config


class BasePage:
    """Base class for all page objects."""

    def __init__(self, driver):
        """
        Initialize base page.

        Args:
            driver: Selenium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self, url: str):
        """
        Open a URL.

        Args:
            url: URL to open
        """
        self.driver.get(url)

    def find_element(self, locator: tuple, timeout: int = None):
        """
        Find an element with explicit wait.

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional custom timeout

        Returns:
            WebElement: Found element
        """
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: tuple):
        """
        Find multiple elements.

        Args:
            locator: Tuple of (By, locator_string)

        Returns:
            List[WebElement]: List of found elements
        """
        return self.driver.find_elements(*locator)

    def click(self, locator: tuple, timeout: int = None):
        """
        Click an element.

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional custom timeout
        """
        element = self.wait_for_clickable(locator, timeout)
        element.click()

    def type_text(self, locator: tuple, text: str, timeout: int = None):
        """
        Type text into an element.

        Args:
            locator: Tuple of (By, locator_string)
            text: Text to type
            timeout: Optional custom timeout
        """
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple, timeout: int = None) -> str:
        """
        Get text from an element.

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional custom timeout

        Returns:
            str: Element text
        """
        element = self.find_element(locator, timeout)
        return element.text

    def is_element_visible(self, locator: tuple, timeout: int = 5) -> bool:
        """
        Check if an element is visible.

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional custom timeout

        Returns:
            bool: True if visible, False otherwise
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator: tuple) -> bool:
        """
        Check if an element is present in DOM.

        Args:
            locator: Tuple of (By, locator_string)

        Returns:
            bool: True if present, False otherwise
        """
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def wait_for_clickable(self, locator: tuple, timeout: int = None):
        """
        Wait for an element to be clickable.

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional custom timeout

        Returns:
            WebElement: Clickable element
        """
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.element_to_be_clickable(locator))

    def wait_for_visible(self, locator: tuple, timeout: int = None):
        """
        Wait for an element to be visible.

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional custom timeout
        """
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_for_url_contains(self, url_part: str, timeout: int = None):
        """
        Wait for URL to contain a specific string.

        Args:
            url_part: String that should be in URL
            timeout: Optional custom timeout
        """
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        wait.until(EC.url_contains(url_part))

    def scroll_to_element(self, locator: tuple):
        """
        Scroll to an element.

        Args:
            locator: Tuple of (By, locator_string)
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def get_current_url(self) -> str:
        """
        Get current page URL.

        Returns:
            str: Current URL
        """
        return self.driver.current_url

    def get_page_title(self) -> str:
        """
        Get page title.

        Returns:
            str: Page title
        """
        return self.driver.title

    def execute_script(self, script: str, *args):
        """
        Execute JavaScript.

        Args:
            script: JavaScript code to execute
            *args: Arguments to pass to the script

        Returns:
            Any: Result of script execution
        """
        return self.driver.execute_script(script, *args)

    def take_screenshot(self, filename: str):
        """
        Take a screenshot.

        Args:
            filename: Path to save screenshot
        """
        self.driver.save_screenshot(f"{Config.SCREENSHOT_DIR}/{filename}")

    def get_elements_in_viewport(self, locator: tuple):
        """
        Get elements that are currently visible in the viewport.

        Args:
            locator: Tuple of (By, locator_string)

        Returns:
            List[WebElement]: Elements that are in viewport
        """
        selector = locator[1]
        visible_items = self.driver.execute_script(f"""
            const elements = document.querySelectorAll('{selector}');
            const inViewport = Array.from(elements).filter(el => {{
                const rect = el.getBoundingClientRect();
                return rect.top >= 0 && rect.bottom <= window.innerHeight;
            }});
            return inViewport;
        """)
        return visible_items

