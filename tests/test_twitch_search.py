from pages.twitch_home_page import TwitchHomePage
from pages.twitch_bottom_navbar import TwitchBottomNavbar
from pages.twitch_search_page import TwitchSearchPage
from pages.twitch_search_result_page import TwitchSearchResultPage
from pages.twitch_stream_page import TwitchStreamPage


class TestTwitchSearch:

    def test_search_and_open_stream(self, driver, base_url):
    
        search_text = "StarCraft II"
        # Step 1: go to Twitch
        home_page = TwitchHomePage(driver)
        home_page.open(base_url)
        
        # Step 2: click in the search icon
        navbar = TwitchBottomNavbar(driver)
        navbar.click_search_icon()
        
        # Step 3: input StarCraft II
        search_page = TwitchSearchPage(driver)
        search_page.click_search_input()
        search_page.enter_search_text(search_text)
        
        # Step 4: Select first result
        search_page.click_result_item_by_index(0)
        
        # Step 5: scroll down 2 times
        result_page = TwitchSearchResultPage(driver)
        result_page.wait_for_stream_items()
        result_page.swipe_page(200,2)
        
        # Step 6: Select one streamer
        result_page.click_stream_item_by_index(1)
        
        # Step 7: on the streamer page wait until all is load and take a screenshot
        stream_page = TwitchStreamPage(driver)
        stream_page.wait_for_video_player()
        stream_page.take_screenshot("stream_page.png")

