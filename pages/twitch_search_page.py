from time import sleep
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TwitchSearchPage(BasePage):

    # Locators
    SEARCH_INPUT = (By.CSS_SELECTOR, 'input[data-a-target="tw-input"]')
    SEARCH_RESULT_ITEMS = (By.CSS_SELECTOR, 'li[class*="Layout-"]')

    def __init__(self, driver):
        super().__init__(driver)

    def is_search_input_visible(self):
        return self.is_element_visible(self.SEARCH_INPUT)

    def click_search_input(self):
        self.click(self.SEARCH_INPUT)

    def enter_search_text(self, text: str):
        self.type_text(self.SEARCH_INPUT, text)
        sleep(1) # wait for search results animation

    def click_result_item_by_index(self, index: int):
        items = self.find_elements(self.SEARCH_RESULT_ITEMS)
        self.wait_for_clickable(items[index])
        items[index].click()

