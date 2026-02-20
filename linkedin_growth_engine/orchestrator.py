"""Main Orchestrator – Coordinates all LinkedIn Growth Engine modules.

Supports the full pipeline:
  1. Profile optimization
  2. Content strategy generation
  3. Hook selection
  4. Post generation
  5. Competitor analysis
  6. Outbound personalization
  7. Performance learning
"""

from __future__ import annotations

import asyncio
import logging
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.agents.profile_optimizer import ProfileOptimizer
from linkedin_growth_engine.agents.content_strategy import ContentStrategyEngine
from linkedin_growth_engine.agents.hook_generator import HookGenerator
from linkedin_growth_engine.agents.lead_magnet import LeadMagnetGenerator
from linkedin_growth_engine.agents.competitor_intel import CompetitorIntelAgent
from linkedin_growth_engine.agents.dm_personalization import DMPersonalizationAgent
from linkedin_growth_engine.agents.content_generator import ContentGenerator
from linkedin_growth_engine.agents.performance_analyzer import PerformanceAnalyzer
from linkedin_growth_engine.utils.file_io import save_json

logger = logging.getLogger(__name__)


class LinkedInGrowthOrchestrator:
    """Central coordinator that runs the full LinkedIn growth pipeline."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.profile_optimizer = ProfileOptimizer(config)
        self.content_strategy = ContentStrategyEngine(config)
        self.hook_generator = HookGenerator(config)
        self.lead_magnet = LeadMagnetGenerator(config)
        self.competitor_intel = CompetitorIntelAgent(config)
        self.dm_personalization = DMPersonalizationAgent(config)
        self.content_generator = ContentGenerator(config)
        self.performance_analyzer = PerformanceAnalyzer(config)

    # ------------------------------------------------------------------ #
    # Full pipeline
    # ------------------------------------------------------------------ #

    async def run_full_pipeline(
        self,
        profile_url: str | None = None,
        profile_text: str | None = None,
        competitor_urls: list[str] | None = None,
        topics: list[str] | None = None,
    ) -> dict[str, Any]:
        """Execute the complete LinkedIn growth workflow.

        Steps:
          1. Optimize profile
          2. Generate content strategy
          3. Generate hooks for priority topics
          4. Generate posts from strategy calendar
          5. Analyze competitors
          6. Generate lead magnets

        Returns a combined results dict.
        """
        results: dict[str, Any] = {}

        # Step 1 – Profile optimization
        logger.info("Step 1: Profile optimization")
        if profile_url:
            results["profile_optimization"] = (
                await self.profile_optimizer.optimize_from_url(profile_url)
            )
        elif profile_text:
            results["profile_optimization"] = (
                self.profile_optimizer.optimize_from_text(profile_text)
            )
        else:
            logger.info("No profile provided, skipping profile optimization")

        # Step 2 – Content strategy
        logger.info("Step 2: Content strategy generation")
        results["content_strategy"] = self.content_strategy.generate()

        # Step 3 – Hooks for priority topics
        logger.info("Step 3: Hook generation")
        strategy = results["content_strategy"]
        hook_topics = topics or []
        if not hook_topics and "authority_topics" in strategy:
            hook_topics = [
                t["topic"] for t in strategy["authority_topics"][:3]
            ]
        if not hook_topics:
            hook_topics = ["personal branding", "industry insights", "career growth"]

        hooks_by_topic: dict[str, Any] = {}
        for topic in hook_topics:
            hooks_by_topic[topic] = self.hook_generator.generate_hooks(
                topic=topic, count=10
            )
        results["hooks"] = hooks_by_topic

        # Step 4 – Generate posts from calendar
        logger.info("Step 4: Post generation")
        calendar = strategy.get("thirty_day_calendar", [])
        posts_to_generate = calendar[:5]  # Generate first 5 days' posts
        generated_posts = []
        for entry in posts_to_generate:
            topic = entry.get("angle", entry.get("pillar", "LinkedIn growth"))
            post_type = entry.get("post_type", "educational")

            # Pick best hook if available
            hook = None
            for t, h_list in hooks_by_topic.items():
                if h_list:
                    hook = h_list[0].get("hook") if isinstance(h_list[0], dict) else None
                    break

            post = self.content_generator.generate(
                topic=topic,
                post_type=post_type,
                hook=hook,
            )
            generated_posts.append(post)
        results["generated_posts"] = generated_posts

        # Step 5 – Competitor analysis
        if competitor_urls:
            logger.info("Step 5: Competitor analysis")
            results["competitor_analysis"] = await self.competitor_intel.analyze(
                competitor_urls
            )
        else:
            logger.info("No competitor URLs provided, skipping competitor analysis")

        # Step 6 – Lead magnets
        logger.info("Step 6: Lead magnet generation")
        results["lead_magnets"] = self.lead_magnet.generate()

        # Save combined pipeline output
        save_json(
            results,
            self.config.output_dir,
            "full_pipeline_results",
        )

        logger.info("Full pipeline complete. Results saved to %s", self.config.output_dir)
        return results

    # ------------------------------------------------------------------ #
    # Individual module runners
    # ------------------------------------------------------------------ #

    async def optimize_profile(
        self, url: str | None = None, text: str | None = None
    ) -> dict[str, Any]:
        """Run profile optimization only."""
        if url:
            return await self.profile_optimizer.optimize_from_url(url)
        if text:
            return self.profile_optimizer.optimize_from_text(text)
        raise ValueError("Provide either a profile URL or profile text")

    def generate_strategy(self, **kwargs) -> dict[str, Any]:
        """Run content strategy generation only."""
        return self.content_strategy.generate(**kwargs)

    def generate_hooks(self, topic: str, **kwargs) -> list[dict[str, Any]]:
        """Run hook generation only."""
        return self.hook_generator.generate_hooks(topic=topic, **kwargs)

    def generate_post(self, topic: str, **kwargs) -> dict[str, Any]:
        """Run content generation only."""
        return self.content_generator.generate(topic=topic, **kwargs)

    def generate_lead_magnets(self, **kwargs) -> dict[str, Any]:
        """Run lead magnet generation only."""
        return self.lead_magnet.generate(**kwargs)

    async def analyze_competitors(
        self, urls: list[str], **kwargs
    ) -> list[dict[str, Any]]:
        """Run competitor analysis only."""
        return await self.competitor_intel.analyze(urls, **kwargs)

    async def personalize_outreach(self, target_url: str) -> dict[str, Any]:
        """Run DM personalization only."""
        return await self.dm_personalization.personalize_from_url(target_url)

    def analyze_performance(self, posts: list[dict[str, Any]]) -> dict[str, Any]:
        """Run performance analysis only."""
        return self.performance_analyzer.analyze(posts)
