from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TwitchBottomNavbar(BasePage):

    # Locators
    BROWSE_BUTTON = (By.CSS_SELECTOR, '[href="/directory"]')

    def __init__(self, driver):
        super().__init__(driver)

    def click_search_icon(self):
        self.click(self.BROWSE_BUTTON)

