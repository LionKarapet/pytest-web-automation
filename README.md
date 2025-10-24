# Selenium Mobile Automation with Python & Pytest

A complete test automation framework using Python, Pytest, and Selenium with Chrome mobile emulation for testing mobile web applications.

## Demo

![Twitch Search Test Demo](screenshots/recordings/twitch_search_demo.gif)

*Automated test: Search for "StarCraft II" on Twitch mobile, scroll through results, and navigate to a streamer's page*

---

## Project Structure

```
selenium-mobile-automation/
├── config/
│   ├── __init__.py
│   └── settings.py              # Configuration and mobile device profiles
├── pages/
│   ├── __init__.py
│   ├── base_page.py             # Base page object with common methods
│   ├── twitch_home_page.py      # Twitch home page
│   ├── twitch_bottom_navbar.py  # Bottom navigation bar
│   ├── twitch_search_page.py    # Search page
│   ├── twitch_search_result_page.py  # Search results page
│   └── twitch_stream_page.py    # Streaming page
├── tests/
│   ├── __init__.py
│   └── test_twitch_search.py    # Twitch search test cases
├── utils/
│   ├── __init__.py
│   └── helpers.py               # Utility functions (scrolling, viewport)
├── screenshots/                 # Auto-generated screenshots on failure
├── test-results/               # HTML reports and logs
├── conftest.py                 # Pytest fixtures and configuration
├── pytest.ini                  # Pytest settings
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md
```

---

## Architecture Overview

### **Page Object Model (POM)**

The framework follows the **Page Object Model** design pattern:

- **`BasePage`**: Parent class with common methods (click, type, wait, scroll)
  - `find_element()`, `click()`, `type_text()`, `get_text()`
  - `is_element_visible()`, `wait_for_clickable()`
  - `get_elements_in_viewport()` - filters elements visible in current viewport
  - `take_screenshot()`, `execute_script()`

- **Page Objects**: Each page extends `BasePage`
  - Define locators as class variables
  - Implement page-specific methods
  - Example: `TwitchSearchPage` has `click_search_input()`, `enter_search_text()`

### **Configuration Management**

- **`config/settings.py`**: Centralized configuration
  - Mobile device profiles (iPhone, Samsung, iPad)
  - Timeouts (implicit, explicit, page load)
  - Screenshot settings
  - Base URLs

### **Test Fixtures**

- **`conftest.py`**: Pytest fixtures available to all tests
  - `driver`: WebDriver with mobile emulation
  - `base_url`: Base URL from CLI or config
  - `device_name`: Device to emulate
  - Auto-screenshot on failure
  - Automatic cleanup

### **Utilities**

- **`utils/helpers.py`**: Helper functions
  - `get_viewport_size()`: Get current viewport dimensions
  - `scroll_by_amount()`: Touch-based scrolling for mobile

---

## Mobile Device Profiles

Pre-configured devices in `config/settings.py`:

| Device | Resolution | Pixel Ratio |
|--------|-----------|-------------|
| iPhone 12 Pro | 390x844 | 3.0 |
| Samsung Galaxy S21 | 360x800 | 3.0 |
| iPad Air | 820x1180 | 2.0 |

---

## Prerequisites

- Python 3.8 or higher
- Google Chrome browser installed
- pip (Python package manager)

---

## Installation

1. **Navigate to the project directory:**
   ```bash
   cd selenium-mobile-automation
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**

   macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

   Windows:
   ```bash
   venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Verify installation:**
   ```bash
   pytest --version
   ```

---

## Running Tests

### Basic Execution

Run all tests (default device: iPhone 12 Pro):
```bash
pytest
```

Run with specific device:
```bash
pytest --device="Samsung Galaxy S21"
```

Run in headless mode:
```bash
pytest --headless
```

Run with custom base URL:
```bash
pytest --base-url="https://m.twitch.tv/"
```

### Run Specific Tests

Specific test file:
```bash
pytest tests/test_twitch_search.py
```

Specific test class:
```bash
pytest tests/test_twitch_search.py::TestTwitchSearch
```

Specific test method:
```bash
pytest tests/test_twitch_search.py::TestTwitchSearch::test_search_and_open_stream
```
---

## Test Reports

### HTML Report

Tests automatically generate an HTML report at `test-results/report.html`.

View the report:
```bash
open test-results/report.html  # macOS
xdg-open test-results/report.html  # Linux
start test-results/report.html  # Windows
```

### Logs

Test logs are saved to `test-results/test.log` with DEBUG level details.

### Screenshots

Screenshots are automatically captured on test failures and saved to `screenshots/` directory with timestamp.

---

## Writing Tests

### Example Test Structure

```python
from pages.twitch_home_page import TwitchHomePage
from pages.twitch_search_page import TwitchSearchPage

class TestTwitchSearch:

    def test_search_and_open_stream(self, driver, base_url):
        # Step 1: Open Twitch
        home_page = TwitchHomePage(driver)
        home_page.open(base_url)
        
        # Step 2: Perform search
        search_page = TwitchSearchPage(driver)
        search_page.click_search_input()
        search_page.enter_search_text("StarCraft II")
        
        # Step 3: Verify results
        assert search_page.is_search_input_visible()
```

### Creating New Page Objects

Extend `BasePage` for new pages:

```python
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MyPage(BasePage):
    # Define locators as class variables
    BUTTON = (By.CSS_SELECTOR, 'button[data-test="submit"]')
    INPUT = (By.CSS_SELECTOR, 'input[type="text"]')

    def __init__(self, driver):
        super().__init__(driver)

    def click_submit_button(self):
        self.click(self.BUTTON)

    def enter_text(self, text):
        self.type_text(self.INPUT, text)
        
    def get_visible_items(self):
        """Get only items visible in viewport"""
        return self.get_elements_in_viewport(self.ITEMS)
```

---

## Key Features

### ✅ Mobile-First Design
- Chrome mobile emulation
- Touch gesture support (swipe scrolling)
- Viewport-aware element detection

### ✅ Page Object Model
- Clean separation of test logic and page interactions
- Reusable components
- Easy maintenance

### ✅ Automatic Reporting
- HTML test reports
- Debug logs
- Failure screenshots with timestamps

### ✅ Flexible Configuration
- CLI options for device, URL, headless mode
- Centralized settings
- Environment variable support

### ✅ Parallel Execution
- Run tests in parallel with pytest-xdist
- Configurable worker count
- Faster test execution

### ✅ Viewport-Aware Actions
- `get_elements_in_viewport()` filters only visible elements
- Prevents clicking on off-screen elements
- More reliable mobile testing

---

## Configuration Options

### Command Line

```bash
pytest \
  --device="Pixel 5" \
  --headless \
  --base-url="https://m.twitch.tv/" \
  -v
```

### Environment Variables

Configure via `.env` file or environment:

- `BROWSER`: Browser to use (default: chrome)
- `HEADLESS`: Run in headless mode (default: false)
- `MOBILE_DEVICE`: Default device (default: iPhone 12 Pro)
- `IMPLICIT_WAIT`: Implicit wait timeout (default: 10)
- `EXPLICIT_WAIT`: Explicit wait timeout (default: 20)
- `PAGE_LOAD_TIMEOUT`: Page load timeout (default: 30)
- `BASE_URL`: Base URL for tests (default: https://m.twitch.tv/)
- `SCREENSHOT_ON_FAILURE`: Take screenshots on failure (default: true)

---

## Dependencies

Core dependencies from `requirements.txt`:

- **selenium**: Browser automation
- **pytest**: Testing framework
- **pytest-html**: HTML test reports
- **pytest-xdist**: Parallel test execution
- **webdriver-manager**: Automatic ChromeDriver management
- **Pillow**: Image processing
- **allure-pytest**: Allure reporting integration
- **python-dotenv**: Environment variable management

---

## Best Practices

1. **Page Objects**: Keep locators and methods in page objects, not tests
2. **Explicit Waits**: Use `wait_for_clickable()`, `is_element_visible()` instead of `sleep()`
3. **Descriptive Names**: Use clear, descriptive names for tests and methods
4. **Test Independence**: Each test should run independently
5. **Viewport Awareness**: Use `get_elements_in_viewport()` for mobile interactions
6. **Clean Up**: Fixtures handle driver cleanup automatically

