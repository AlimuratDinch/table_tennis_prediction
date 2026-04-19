import time

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BaseScraper:
    """
    Base class for web scraping using Selenium
    """

    def __init__(self, url=None, driver=None):
        self.url = url
        self.driver = driver

    def start_driver(self):
        """
        Starts a Chrome WebDriver in headless mode
        """
        try:
            options = webdriver.ChromeOptions()
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")

            self.driver = webdriver.Chrome(options=options)

        except WebDriverException as e:
            raise RuntimeError(f"Failed to start Chrome: {e}")

    def load_page(self, url=None):
        """
        Loads a web page in the browser

        Args:
            url (str): Optional URL to load
        """
        if url:
            self.url = url
        if not self.url:
            raise ValueError("No URL provided.")

        self.driver.get(self.url)

    def wait_for_element(self, by, value, timeout=30):
        """
        Waits for an element to appear on the page

        Args:
            by: Selenium locator type
            value (str): Locator value
            timeout (int): Max wait time
        """
        WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((by, value)))

    def get_soup(self, delay=2):
        """
        Returns BeautifulSoup object of current page

        Args:
            delay (int): Wait time before parsing

        Returns:
            BeautifulSoup: Parsed HTML
        """
        time.sleep(delay)
        return BeautifulSoup(self.driver.page_source, "html.parser")

    def close(self):
        """
        Closes the browser session
        """
        try:
            if self.driver:
                self.driver.quit()
        except Exception:
            pass
