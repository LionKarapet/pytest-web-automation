"""Utility helper functions."""

import time
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions import interaction


def get_viewport_size(driver):
    """
    Get current viewport size.

    Args:
        driver: Selenium WebDriver instance

    Returns:
        dict: Dictionary with 'width' and 'height' keys
    """
    return driver.execute_script("""
        return {
            width: window.innerWidth,
            height: window.innerHeight
        };
    """)


def scroll_by_amount(driver, pixels: int, pause_time: float = 0.5):
    """
    Scroll by specific pixel amount using touch simulation for mobile.

    Args:
        driver: Selenium WebDriver instance
        pixels: Number of pixels to scroll (positive = down, negative = up)
        pause_time: Pause time after scroll in seconds
    """
    # Get viewport height
    viewport = get_viewport_size(driver)
    width = viewport['width'] // 2
    start_y = viewport['height'] // 2
    end_y = start_y - pixels
    
    # Perform touch swipe
    actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "finger"))
    actions.pointer_action.move_to_location(width, start_y)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(0.1)
    actions.pointer_action.move_to_location(width, end_y)
    actions.pointer_action.release()
    actions.perform()
    
    time.sleep(pause_time)
