import asyncio
from playwright.async_api import async_playwright
from config.settings import HEADLESS

class BaseCrawler:
    def __init__(self):
        self.browser = None
        self.context = None
        self.page = None
        self.playwright = None

    async def start_browser(self):
        """Starts the Playwright browser."""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=HEADLESS)
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()

    async def close_browser(self):
        """Closes the browser and stops Playwright."""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def crawl(self, url):
        """
        Abstract method to be implemented by child classes.
        Should return a list of dictionaries containing post data.
        """
        raise NotImplementedError("Subclasses must implement the crawl method")

    async def get_page_content(self, url):
        """Helper to navigate to a page and return its content."""
        if not self.page:
            await self.start_browser()
        
        try:
            await self.page.goto(url, timeout=60000)
            await self.page.wait_for_load_state("networkidle")
            return await self.page.content()
        except Exception as e:
            print(f"Error accessing {url}: {e}")
            return None
