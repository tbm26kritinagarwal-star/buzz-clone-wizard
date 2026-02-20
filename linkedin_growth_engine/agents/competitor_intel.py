"""Competitor Intelligence Agent.

Uses Playwright browser automation to extract competitor LinkedIn posts
and engagement metrics, then analyzes content patterns and identifies gaps.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.utils.llm_client import LLMClient
from linkedin_growth_engine.utils.browser import LinkedInBrowser
from linkedin_growth_engine.utils.file_io import save_json

logger = logging.getLogger(__name__)

ANALYSIS_SYSTEM_PROMPT = """\
You are a competitive intelligence analyst specializing in LinkedIn content
strategy. Given a set of competitor posts with engagement data, provide a
comprehensive competitive analysis.

Respond ONLY with valid JSON matching this schema:

{
  "competitor_name": "<string>",
  "profile_url": "<string>",
  "overview": "<2-3 sentence summary of their LinkedIn presence>",
  "top_performing_posts": [
    {
      "post_snippet": "<first 100 chars of the post>",
      "estimated_engagement": "<string>",
      "why_it_worked": "<string>",
      "hook_style": "<curiosity|contrarian|authority|story|data|pain>",
      "content_type": "<educational|contrarian|story|authority|list|lead_gen|engagement>"
    }
  ],
  "content_themes": [
    {"theme": "<string>", "frequency": "<string>", "engagement_level": "<high|medium|low>"}
  ],
  "hook_style_breakdown": {
    "primary_style": "<string>",
    "secondary_style": "<string>",
    "style_distribution": {"curiosity": <pct>, "contrarian": <pct>, "authority": <pct>, "story": <pct>, "data": <pct>, "pain": <pct>}
  },
  "posting_patterns": {
    "estimated_frequency": "<string>",
    "content_type_mix": {"educational": <pct>, "story": <pct>, "promotional": <pct>, "engagement": <pct>},
    "average_post_length": "<short|medium|long>"
  },
  "strengths": ["<strength1>", "<strength2>", "<strength3>"],
  "weaknesses": ["<weakness1>", "<weakness2>", "<weakness3>"],
  "content_gaps": [
    {"gap": "<string>", "opportunity": "<string>"}
  ],
  "opportunity_recommendations": [
    {"recommendation": "<string>", "priority": "<high|medium|low>", "rationale": "<string>"}
  ],
  "differentiation_suggestions": ["<suggestion1>", "<suggestion2>", "<suggestion3>"]
}
"""


class CompetitorIntelAgent:
    """Extracts and analyzes competitor LinkedIn content and engagement."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    async def analyze(
        self, competitor_urls: list[str], max_posts_per: int = 20
    ) -> list[dict[str, Any]]:
        """Scrape competitor profiles and posts, then analyze."""
        browser = LinkedInBrowser(self.config)
        all_results: list[dict[str, Any]] = []

        try:
            await browser.start()

            for url in competitor_urls:
                logger.info("Analyzing competitor: %s", url)

                # Extract profile info
                profile = await browser.extract_profile(url)

                # Extract recent posts
                posts = await browser.extract_recent_posts(url, max_posts=max_posts_per)

                # Analyze with LLM
                analysis = self._analyze_competitor(profile, posts)
                all_results.append(analysis)

        finally:
            await browser.close()

        # Save combined report
        save_json(
            all_results,
            self.config.output_dir / "competitor_intel",
            "competitor_analysis",
        )
        return all_results

    def analyze_from_data(
        self, profile_data: dict[str, Any], posts: list[dict[str, Any]]
    ) -> dict[str, Any]:
        """Analyze pre-collected competitor data (no browser needed)."""
        result = self._analyze_competitor(profile_data, posts)
        save_json(
            result, self.config.output_dir / "competitor_intel", "competitor_analysis"
        )
        return result

    def _analyze_competitor(
        self, profile: dict[str, Any], posts: list[dict[str, Any]]
    ) -> dict[str, Any]:
        """Run LLM analysis on competitor data."""
        posts_text = ""
        for i, post in enumerate(posts, 1):
            posts_text += f"\n--- Post {i} ---\n"
            posts_text += f"Text: {post.get('text', 'N/A')[:500]}\n"
            posts_text += f"Reactions: {post.get('reactions', 'N/A')}\n"
            posts_text += f"Comments: {post.get('comments', 'N/A')}\n"

        user_prompt = (
            f"Competitor profile:\n"
            f"URL: {profile.get('url', 'N/A')}\n"
            f"Name: {profile.get('name', 'N/A')}\n"
            f"Headline: {profile.get('headline', 'N/A')}\n"
            f"About: {profile.get('about', 'N/A')[:300]}\n\n"
            f"My niche: {self.config.user_niche}\n"
            f"My audience: {self.config.user_target_audience}\n\n"
            f"Recent posts ({len(posts)} total):\n{posts_text}\n\n"
            "Provide a comprehensive competitive analysis with content gap "
            "identification and opportunity recommendations."
        )

        return self.llm.chat_json(
            system_prompt=ANALYSIS_SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.5,
            max_tokens=5000,
        )
