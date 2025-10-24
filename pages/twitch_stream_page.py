from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class TwitchStreamPage(BasePage):

    # Locators
    VIDEO_PLAYER = (By.CSS_SELECTOR, 'div[data-a-target="ax-overlay"]')

    def __init__(self, driver):
        super().__init__(driver)

    def wait_for_video_player(self):
        self.wait_for_visible(self.VIDEO_PLAYER)


