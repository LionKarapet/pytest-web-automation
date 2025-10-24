"""Configuration settings for the test automation framework."""

import os
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class MobileDevice:
    """Mobile device configuration."""
    name: str
    user_agent: str
    width: int
    height: int
    pixel_ratio: float
    touch: bool = True


# Mobile device profiles
MOBILE_DEVICES = {
    "iPhone 12 Pro": MobileDevice(
        name="iPhone 12 Pro",
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1",
        width=390,
        height=844,
        pixel_ratio=3.0
    ),
    "Samsung Galaxy S21": MobileDevice(
        name="Samsung Galaxy S21",
        user_agent="Mozilla/5.0 (Linux; Android 11; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36",
        width=360,
        height=800,
        pixel_ratio=3.0
    ),
    "iPad Air": MobileDevice(
        name="iPad Air",
        user_agent="Mozilla/5.0 (iPad; CPU OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1",
        width=820,
        height=1180,
        pixel_ratio=2.0
    )
}


class Config:
    """Base configuration class."""

    # Browser settings
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

    # Mobile settings
    DEFAULT_MOBILE_DEVICE = os.getenv("MOBILE_DEVICE", "iPhone 12 Pro")

    # Timeouts (in seconds)
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "20"))
    PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))

    # Screenshots
    SCREENSHOT_ON_FAILURE = os.getenv("SCREENSHOT_ON_FAILURE", "true").lower() == "true"
    SCREENSHOT_DIR = "screenshots"

    # URLs
    BASE_URL = os.getenv("BASE_URL", "https://m.twitch.tv/")

    @classmethod
    def get_mobile_device(cls, device_name: str = None) -> MobileDevice:
        """Get mobile device configuration by name."""
        device_name = device_name or cls.DEFAULT_MOBILE_DEVICE
        if device_name not in MOBILE_DEVICES:
            raise ValueError(f"Unknown device: {device_name}. Available: {list(MOBILE_DEVICES.keys())}")
        return MOBILE_DEVICES[device_name]

    @classmethod
    def get_chrome_mobile_options(cls, device_name: str = None) -> Dict[str, Any]:
        """Get Chrome options for mobile emulation."""
        device = cls.get_mobile_device(device_name)

        mobile_emulation = {
            "deviceMetrics": {
                "width": device.width,
                "height": device.height,
                "pixelRatio": device.pixel_ratio,
                "touch": device.touch
            },
            "userAgent": device.user_agent
        }

        return {
            "mobileEmulation": mobile_emulation
        }

