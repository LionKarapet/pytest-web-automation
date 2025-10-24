from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.helpers import scroll_by_amount
from time import sleep


class TwitchSearchResultPage(BasePage):
    # Locators
    HEADER = (By.CSS_SELECTOR, 'h1[class*="CoreText-"]')
    STREAM_ITEMS = (By.CSS_SELECTOR, 'div[class*="ScAspectRatio"] img')

    def __init__(self, driver):
        super().__init__(driver)

    def get_header_text(self):
        return self.get_text(self.HEADER)

    def wait_for_stream_items(self):
        self.wait_for_visible(self.STREAM_ITEMS)

    def swipe_page(self, amount: int = 100, times: int = 1):
        for _ in range(times):
            scroll_by_amount(self.driver, amount)

    def click_stream_item_by_index(self, index: int):
        visible_items = self.get_elements_in_viewport(self.STREAM_ITEMS)
        visible_items[index].click()

