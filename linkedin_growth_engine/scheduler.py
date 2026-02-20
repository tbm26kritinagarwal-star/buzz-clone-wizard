"""Automation & Scheduling for LinkedIn Growth Engine.

Supports:
  - Weekly content planning (configurable day)
  - Daily competitor analysis (configurable hour)
  - On-demand outbound personalization
  - File-based output for all scheduled runs
"""

from __future__ import annotations

import asyncio
import logging
import signal
import sys
from datetime import datetime, timedelta
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.orchestrator import LinkedInGrowthOrchestrator

logger = logging.getLogger(__name__)

DAY_MAP = {
    "monday": 0,
    "tuesday": 1,
    "wednesday": 2,
    "thursday": 3,
    "friday": 4,
    "saturday": 5,
    "sunday": 6,
}


class GrowthScheduler:
    """Schedules recurring LinkedIn growth tasks."""

    def __init__(
        self,
        config: LinkedInConfig,
        competitor_urls: list[str] | None = None,
    ) -> None:
        self.config = config
        self.orchestrator = LinkedInGrowthOrchestrator(config)
        self.competitor_urls = competitor_urls or []
        self._running = False

    # ------------------------------------------------------------------ #
    # Scheduled task implementations
    # ------------------------------------------------------------------ #

    async def weekly_content_planning(self) -> dict[str, Any]:
        """Run weekly content strategy + hook generation + batch post creation."""
        logger.info("Running weekly content planning...")
        strategy = self.orchestrator.generate_strategy()

        # Generate hooks for each pillar
        pillars = strategy.get("content_pillars", [])
        hooks: dict[str, Any] = {}
        for pillar in pillars[:4]:
            name = pillar.get("pillar", "general")
            hooks[name] = self.orchestrator.generate_hooks(topic=name, count=8)

        # Generate first week of posts from calendar
        calendar = strategy.get("thirty_day_calendar", [])
        posts = []
        for entry in calendar[:7]:
            topic = entry.get("angle", entry.get("pillar", "LinkedIn growth"))
            post = self.orchestrator.generate_post(
                topic=topic,
                post_type=entry.get("post_type", "educational"),
            )
            posts.append(post)

        result = {
            "strategy": strategy,
            "hooks": hooks,
            "weekly_posts": posts,
            "run_at": datetime.now().isoformat(),
        }
        logger.info("Weekly content planning complete")
        return result

    async def daily_competitor_analysis(self) -> list[dict[str, Any]]:
        """Run daily competitor monitoring."""
        if not self.competitor_urls:
            logger.warning("No competitor URLs configured, skipping analysis")
            return []

        logger.info("Running daily competitor analysis...")
        results = await self.orchestrator.analyze_competitors(self.competitor_urls)
        logger.info("Daily competitor analysis complete")
        return results

    async def on_demand_outreach(self, target_url: str) -> dict[str, Any]:
        """Run outbound personalization on demand."""
        logger.info("Running outbound personalization for %s", target_url)
        return await self.orchestrator.personalize_outreach(target_url)

    # ------------------------------------------------------------------ #
    # Scheduler loop
    # ------------------------------------------------------------------ #

    async def run(self) -> None:
        """Start the scheduler loop.

        Runs until interrupted (Ctrl+C / SIGINT).
        """
        self._running = True

        def _stop(*_):
            logger.info("Scheduler shutting down...")
            self._running = False

        signal.signal(signal.SIGINT, _stop)
        signal.signal(signal.SIGTERM, _stop)

        logger.info(
            "Scheduler started. Content planning: every %s. "
            "Competitor analysis: daily at %02d:00.",
            self.config.content_plan_day,
            self.config.competitor_analysis_hour,
        )

        plan_day = DAY_MAP.get(self.config.content_plan_day.lower(), 6)

        while self._running:
            now = datetime.now()

            # Weekly content planning check
            if now.weekday() == plan_day and now.hour == 9 and now.minute == 0:
                try:
                    await self.weekly_content_planning()
                except Exception:
                    logger.exception("Weekly content planning failed")

            # Daily competitor analysis check
            if now.hour == self.config.competitor_analysis_hour and now.minute == 0:
                try:
                    await self.daily_competitor_analysis()
                except Exception:
                    logger.exception("Daily competitor analysis failed")

            # Sleep 60 seconds before next check
            await asyncio.sleep(60)

        logger.info("Scheduler stopped.")

    # ------------------------------------------------------------------ #
    # Single-run helpers (for cron-based scheduling)
    # ------------------------------------------------------------------ #

    async def run_once(self, task: str, **kwargs) -> Any:
        """Run a single scheduled task by name.

        Useful for cron-based scheduling or manual triggering.

        Args:
            task: One of 'weekly_content', 'daily_competitor', 'outreach'.
            **kwargs: Extra args passed to the task function.
        """
        if task == "weekly_content":
            return await self.weekly_content_planning()
        elif task == "daily_competitor":
            return await self.daily_competitor_analysis()
        elif task == "outreach":
            target = kwargs.get("target_url")
            if not target:
                raise ValueError("outreach task requires 'target_url' kwarg")
            return await self.on_demand_outreach(target)
        else:
            raise ValueError(
                f"Unknown task: {task}. Use 'weekly_content', "
                "'daily_competitor', or 'outreach'."
            )
