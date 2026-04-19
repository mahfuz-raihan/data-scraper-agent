import asyncio
from typing import Optional, List
from playwright.async_api import async_playwright, Browser, BrowserContext, Page


class BrowserManager:
    """Manages the lifecycle of Playwright browser instances.
    A production grade browser wrapper around Playwright to manage browser sessions,
    tabs (pages), and instractions safely.
    """

    def __init__(self, headless: bool = False):
        self.headless = headless
        self._playwright = None
        self._browser: Optional[Browser] = None
        self._context: Optionals[BrowserContext] = None
        self.current_page: Optional[Page] = None

    async def __aenter__(self):
        await self.start()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.stop()
    
    