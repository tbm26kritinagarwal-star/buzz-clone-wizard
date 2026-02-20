"""LinkedIn Profile Optimization Agent.

Analyzes and optimizes LinkedIn profiles for personal branding,
niche clarity, ICP targeting, and conversion strength.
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
You are an elite LinkedIn profile optimization consultant who has helped
thousands of founders, creators, and executives build high-converting LinkedIn
profiles. You specialize in personal branding, niche positioning, and turning
LinkedIn profiles into lead-generation machines.

When given a LinkedIn profile (or profile text), analyze it across these
dimensions and provide actionable, specific recommendations:

1. **Headline** – Is it clear, benefit-driven, and niche-specific? Does it
   speak to the Ideal Customer Profile (ICP)?
2. **About Section** – Does it tell a compelling story, demonstrate authority,
   address ICP pain points, and include a clear CTA?
3. **Experience** – Are roles framed as achievements (not job descriptions)?
   Do they reinforce the personal brand narrative?
4. **Keywords & SEO** – Are the right keywords present for discoverability?
5. **Positioning & Niche Clarity** – Is the niche obvious within 3 seconds?
   Is the value proposition differentiated?
6. **ICP Targeting** – Does the profile speak directly to the ideal audience?
7. **Conversion Strength** – Are there clear next steps, CTAs, social proof,
   and trust signals?

Respond ONLY with valid JSON matching this schema:
{
  "analysis": {
    "headline_score": <1-10>,
    "headline_feedback": "<string>",
    "about_score": <1-10>,
    "about_feedback": "<string>",
    "experience_score": <1-10>,
    "experience_feedback": "<string>",
    "keyword_score": <1-10>,
    "keyword_feedback": "<string>",
    "positioning_score": <1-10>,
    "positioning_feedback": "<string>",
    "icp_targeting_score": <1-10>,
    "icp_targeting_feedback": "<string>",
    "conversion_score": <1-10>,
    "conversion_feedback": "<string>",
    "overall_score": <1-10>
  },
  "optimized_headline": "<string – rewritten headline>",
  "optimized_headline_alternatives": ["<alt 1>", "<alt 2>", "<alt 3>"],
  "optimized_about": "<string – rewritten about section>",
  "featured_section_ideas": [
    {"title": "<string>", "description": "<string>", "format": "<post|article|link|document>"}
  ],
  "banner_messaging_suggestions": ["<suggestion 1>", "<suggestion 2>", "<suggestion 3>"],
  "positioning_recommendations": [
    {"area": "<string>", "recommendation": "<string>"}
  ],
  "keyword_recommendations": ["<kw1>", "<kw2>", "..."],
  "quick_wins": ["<actionable item 1>", "<actionable item 2>", "..."]
}
"""


class ProfileOptimizer:
    """Analyzes LinkedIn profiles and generates optimization recommendations."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    async def optimize_from_url(self, profile_url: str) -> dict[str, Any]:
        """Scrape a LinkedIn profile and produce optimization recommendations."""
        browser = LinkedInBrowser(self.config)
        try:
            await browser.start()
            profile_data = await browser.extract_profile(profile_url)
        finally:
            await browser.close()

        return self._analyze(profile_data)

    def optimize_from_text(self, profile_text: str) -> dict[str, Any]:
        """Analyze exported/pasted profile text."""
        return self._analyze({"raw_text": profile_text})

    def _analyze(self, profile_data: dict[str, Any]) -> dict[str, Any]:
        """Run the LLM analysis on profile data."""
        user_context = self._build_context()

        user_prompt = (
            "Here is the LinkedIn profile data to analyze:\n\n"
            f"{_format_profile(profile_data)}\n\n"
            f"{user_context}\n\n"
            "Provide your full analysis and optimized recommendations as JSON."
        )

        result = self.llm.chat_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.6,
        )

        # Persist output
        save_json(result, self.config.output_dir / "profile_optimization", "profile_opt")
        return result

    def _build_context(self) -> str:
        parts = []
        if self.config.user_niche:
            parts.append(f"User's niche: {self.config.user_niche}")
        if self.config.user_target_audience:
            parts.append(f"Target audience: {self.config.user_target_audience}")
        if self.config.user_icp:
            parts.append(f"Ideal Customer Profile: {self.config.user_icp}")
        if self.config.user_goals:
            parts.append(f"Goals: {', '.join(self.config.user_goals)}")
        return "\n".join(parts) if parts else ""


def _format_profile(data: dict[str, Any]) -> str:
    """Turn profile dict into readable text for the LLM."""
    if "raw_text" in data:
        return data["raw_text"]

    lines = []
    for key in ("name", "headline", "about", "location"):
        if key in data:
            lines.append(f"{key.title()}: {data[key]}")
    if "experience" in data:
        lines.append("Experience:")
        for exp in data["experience"]:
            lines.append(f"  - {exp}")
    return "\n".join(lines)
