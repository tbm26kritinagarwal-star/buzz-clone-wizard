"""Outbound DM Personalization Agent.

Generates personalized LinkedIn connection messages, follow-up sequences,
and value-driven outreach based on target profile analysis.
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

SYSTEM_PROMPT = """\
You are an expert LinkedIn outreach strategist who writes personalized,
non-spammy connection requests and follow-up sequences that get responses.
You understand that the best outreach adds value first and asks later.

Given a target profile and the sender's positioning, create personalized
outreach sequences in multiple tones.

Respond ONLY with valid JSON matching this schema:

{
  "target_summary": {
    "name": "<string>",
    "role": "<string>",
    "niche": "<inferred niche>",
    "interests": ["<interest1>", "<interest2>"],
    "recent_activity_themes": ["<theme1>", "<theme2>"],
    "personalization_hooks": ["<hook1>", "<hook2>", "<hook3>"]
  },
  "connection_requests": {
    "authority": {
      "message": "<300 char max connection note>",
      "strategy": "<why this works>"
    },
    "conversational": {
      "message": "<300 char max connection note>",
      "strategy": "<why this works>"
    },
    "consultative": {
      "message": "<300 char max connection note>",
      "strategy": "<why this works>"
    }
  },
  "follow_up_sequences": {
    "authority": [
      {"day": <int>, "message": "<string>", "objective": "<string>"},
      {"day": <int>, "message": "<string>", "objective": "<string>"},
      {"day": <int>, "message": "<string>", "objective": "<string>"}
    ],
    "conversational": [
      {"day": <int>, "message": "<string>", "objective": "<string>"},
      {"day": <int>, "message": "<string>", "objective": "<string>"},
      {"day": <int>, "message": "<string>", "objective": "<string>"}
    ],
    "consultative": [
      {"day": <int>, "message": "<string>", "objective": "<string>"},
      {"day": <int>, "message": "<string>", "objective": "<string>"},
      {"day": <int>, "message": "<string>", "objective": "<string>"}
    ]
  },
  "value_messages": [
    {
      "context": "<when to send this>",
      "message": "<string>",
      "tone": "<authority|conversational|consultative>"
    }
  ],
  "engagement_strategy": {
    "pre_outreach_actions": ["<action1>", "<action2>"],
    "post_connect_actions": ["<action1>", "<action2>"],
    "nurture_tips": ["<tip1>", "<tip2>"]
  }
}
"""


class DMPersonalizationAgent:
    """Generates personalized LinkedIn outreach sequences."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    async def personalize_from_url(self, target_url: str) -> dict[str, Any]:
        """Scrape target profile and generate personalized outreach."""
        browser = LinkedInBrowser(self.config)
        try:
            await browser.start()
            profile = await browser.extract_profile(target_url)
            posts = await browser.extract_recent_posts(target_url, max_posts=5)
        finally:
            await browser.close()

        return self._generate_outreach(profile, posts)

    def personalize_from_data(
        self,
        profile_data: dict[str, Any],
        recent_posts: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Generate outreach from pre-collected profile data."""
        return self._generate_outreach(profile_data, recent_posts or [])

    def _generate_outreach(
        self, profile: dict[str, Any], posts: list[dict[str, Any]]
    ) -> dict[str, Any]:
        """Run LLM to generate personalized outreach."""
        posts_text = ""
        for p in posts[:5]:
            posts_text += f"- {p.get('text', '')[:200]}\n"

        user_prompt = (
            "TARGET PROFILE:\n"
            f"Name: {profile.get('name', 'Unknown')}\n"
            f"Headline: {profile.get('headline', 'N/A')}\n"
            f"About: {profile.get('about', 'N/A')[:300]}\n"
            f"Location: {profile.get('location', 'N/A')}\n"
            f"Recent posts:\n{posts_text}\n\n"
            "SENDER CONTEXT (me):\n"
            f"Niche: {self.config.user_niche}\n"
            f"Target audience: {self.config.user_target_audience}\n"
            f"ICP: {self.config.user_icp}\n"
            f"Goals: {', '.join(self.config.user_goals) if self.config.user_goals else 'Build relationships and generate leads'}\n\n"
            "Generate personalized connection messages, follow-up sequences, "
            "and value-driven outreach in all three tone options."
        )

        result = self.llm.chat_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.7,
        )

        save_json(
            result,
            self.config.output_dir / "dm_outreach",
            f"outreach_{profile.get('name', 'target').replace(' ', '_').lower()}",
        )
        return result
