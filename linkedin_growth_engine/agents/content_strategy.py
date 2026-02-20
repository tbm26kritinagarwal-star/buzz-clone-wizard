"""Viral Content Strategy Engine.

Generates a structured LinkedIn content strategy including content pillars,
themes, post types, authority topics, storytelling angles, and a 30-day
content calendar.
"""

from __future__ import annotations

import logging
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.utils.llm_client import LLMClient
from linkedin_growth_engine.utils.file_io import save_json, save_csv

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """\
You are a world-class LinkedIn content strategist who has built multiple
7-figure personal brands on LinkedIn. You specialize in designing content
strategies that combine authority building, audience growth, engagement
optimization, and lead generation.

Given a user's niche, audience, and goals, create a comprehensive LinkedIn
content strategy. Respond ONLY with valid JSON matching this schema:

{
  "strategy_summary": "<2-3 sentence overview of the strategy>",
  "content_pillars": [
    {
      "pillar": "<name>",
      "description": "<what this pillar covers>",
      "percentage_of_content": <int 0-100>,
      "example_topics": ["<topic1>", "<topic2>", "<topic3>"]
    }
  ],
  "themes": [
    {"theme": "<name>", "description": "<string>", "frequency": "<weekly|biweekly|monthly>"}
  ],
  "post_type_mix": [
    {"type": "<educational|contrarian|story|authority|list|lead_gen|engagement>", "percentage": <int>, "description": "<when to use>"}
  ],
  "authority_topics": [
    {"topic": "<string>", "angle": "<string>", "content_ideas": ["<idea1>", "<idea2>"]}
  ],
  "storytelling_angles": [
    {"angle": "<string>", "description": "<string>", "example_hook": "<string>"}
  ],
  "lead_gen_content_mix": [
    {"type": "<string>", "description": "<string>", "cta_style": "<string>"}
  ],
  "thirty_day_calendar": [
    {
      "day": <1-30>,
      "weekday": "<Monday|Tuesday|...>",
      "post_type": "<string>",
      "pillar": "<string>",
      "angle": "<string – brief post angle/topic>",
      "objective": "<awareness|engagement|authority|lead_gen>",
      "hook_style": "<curiosity|contrarian|authority|story|data|pain>"
    }
  ],
  "posting_guidelines": {
    "best_times": ["<time1>", "<time2>"],
    "frequency": "<string>",
    "engagement_tips": ["<tip1>", "<tip2>", "<tip3>"]
  }
}
"""


class ContentStrategyEngine:
    """Generates a full LinkedIn content strategy and 30-day calendar."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    def generate(
        self,
        niche: str | None = None,
        audience: str | None = None,
        goals: list[str] | None = None,
    ) -> dict[str, Any]:
        """Generate a content strategy.

        Falls back to config values when args are not supplied.
        """
        niche = niche or self.config.user_niche
        audience = audience or self.config.user_target_audience
        goals = goals or self.config.user_goals

        user_prompt = (
            f"Niche: {niche}\n"
            f"Target audience: {audience}\n"
            f"Goals: {', '.join(goals) if goals else 'Grow authority and generate leads'}\n"
            f"ICP: {self.config.user_icp or 'Not specified'}\n\n"
            "Create a complete LinkedIn content strategy with a 30-day calendar."
        )

        result = self.llm.chat_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.7,
            max_tokens=6000,
        )

        # Persist
        out_dir = self.config.output_dir / "content_strategy"
        save_json(result, out_dir, "content_strategy")

        # Also save the calendar as CSV for easy use
        if "thirty_day_calendar" in result:
            save_csv(result["thirty_day_calendar"], out_dir, "30day_calendar")

        return result
