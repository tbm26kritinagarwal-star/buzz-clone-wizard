"""Playwright browser automation utilities for LinkedIn scraping."""

from __future__ import annotations

import asyncio
import logging
import random
import time
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig

logger = logging.getLogger(__name__)


class LinkedInBrowser:
    """Manages a Playwright browser session for LinkedIn page extraction."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self._playwright = None
        self._browser = None
        self._context = None
        self._page = None

    async def start(self) -> None:
        """Launch browser and log in to LinkedIn."""
        from playwright.async_api import async_playwright

        self._playwright = await async_playwright().start()
        self._browser = await self._playwright.chromium.launch(
            headless=self.config.headless
        )
        self._context = await self._browser.new_context(
            viewport={"width": 1280, "height": 900},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
        )
        self._page = await self._context.new_page()

        if self.config.linkedin_email and self.config.linkedin_password:
            await self._login()

    async def _login(self) -> None:
        """Perform LinkedIn login."""
        page = self._page
        await page.goto("https://www.linkedin.com/login", wait_until="networkidle")
        await page.fill("#username", self.config.linkedin_email)
        await page.fill("#password", self.config.linkedin_password)
        await page.click('button[type="submit"]')
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(self.config.page_load_wait)
        logger.info("LinkedIn login completed")

    async def _random_delay(self) -> None:
        """Wait a random amount of time to mimic human behavior."""
        delay = random.uniform(
            self.config.request_delay_min, self.config.request_delay_max
        )
        await asyncio.sleep(delay)

    # --------------------------------------------------------------------- #
    # Profile extraction
    # --------------------------------------------------------------------- #

    async def extract_profile(self, profile_url: str) -> dict[str, Any]:
        """Extract key sections from a LinkedIn profile page."""
        page = self._page
        await self._random_delay()
        await page.goto(profile_url, wait_until="networkidle")
        await asyncio.sleep(self.config.page_load_wait)

        profile: dict[str, Any] = {"url": profile_url}

        # Name
        name_el = await page.query_selector("h1.text-heading-xlarge")
        if name_el:
            profile["name"] = (await name_el.inner_text()).strip()

        # Headline
        headline_el = await page.query_selector("div.text-body-medium.break-words")
        if headline_el:
            profile["headline"] = (await headline_el.inner_text()).strip()

        # About section
        about_section = await page.query_selector(
            'section:has(div#about) div.display-flex.ph5 span[aria-hidden="true"]'
        )
        if about_section:
            profile["about"] = (await about_section.inner_text()).strip()

        # Experience entries
        experience_items = await page.query_selector_all(
            "section:has(div#experience) li.artdeco-list__item"
        )
        experiences = []
        for item in experience_items[:10]:
            text = (await item.inner_text()).strip()
            if text:
                experiences.append(text)
        profile["experience"] = experiences

        # Location
        location_el = await page.query_selector(
            "span.text-body-small.inline.t-black--light.break-words"
        )
        if location_el:
            profile["location"] = (await location_el.inner_text()).strip()

        return profile

    # --------------------------------------------------------------------- #
    # Post extraction
    # --------------------------------------------------------------------- #

    async def extract_recent_posts(
        self, profile_url: str, max_posts: int = 20
    ) -> list[dict[str, Any]]:
        """Extract recent posts from a LinkedIn profile's activity page."""
        page = self._page
        activity_url = profile_url.rstrip("/") + "/recent-activity/all/"
        await self._random_delay()
        await page.goto(activity_url, wait_until="networkidle")
        await asyncio.sleep(self.config.page_load_wait)

        # Scroll to load more posts
        for _ in range(3):
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)

        post_containers = await page.query_selector_all(
            "div.feed-shared-update-v2"
        )

        posts: list[dict[str, Any]] = []
        for container in post_containers[:max_posts]:
            post: dict[str, Any] = {}

            # Post text
            text_el = await container.query_selector(
                'span.break-words span[dir="ltr"]'
            )
            if text_el:
                post["text"] = (await text_el.inner_text()).strip()
            else:
                span_el = await container.query_selector("span.break-words")
                if span_el:
                    post["text"] = (await span_el.inner_text()).strip()

            # Engagement counts
            reactions_el = await container.query_selector(
                "span.social-details-social-counts__reactions-count"
            )
            if reactions_el:
                post["reactions"] = (await reactions_el.inner_text()).strip()

            comments_el = await container.query_selector(
                "button.social-details-social-counts__comments"
            )
            if comments_el:
                post["comments"] = (await comments_el.inner_text()).strip()

            if post.get("text"):
                posts.append(post)

        return posts

    # --------------------------------------------------------------------- #
    # Cleanup
    # --------------------------------------------------------------------- #

    async def close(self) -> None:
        """Close browser and playwright."""
        if self._browser:
            await self._browser.close()
        if self._playwright:
            await self._playwright.stop()
