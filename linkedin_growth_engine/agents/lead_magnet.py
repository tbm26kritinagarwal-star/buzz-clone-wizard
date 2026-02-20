"""Lead Magnet Generator.

Creates LinkedIn-aligned lead magnets (checklists, frameworks, guides,
swipe files) based on niche and audience pain points.
"""

from __future__ import annotations

import logging
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.utils.llm_client import LLMClient
from linkedin_growth_engine.utils.file_io import save_json

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """\
You are a lead magnet creation expert specializing in LinkedIn-driven lead
generation. You create irresistible free resources that convert LinkedIn
connections into email subscribers and qualified leads.

Given a niche, audience, and their pain points, design LinkedIn-optimized
lead magnets. Each lead magnet should be something a professional would
eagerly download after seeing a LinkedIn post about it.

Respond ONLY with valid JSON matching this schema:

{
  "lead_magnets": [
    {
      "title": "<compelling title>",
      "type": "<checklist|framework|guide|swipe_file|template|toolkit|cheat_sheet|worksheet|playbook|resource_list>",
      "hook_angle": "<1-sentence positioning angle for LinkedIn post>",
      "description": "<2-3 sentence description of what's inside>",
      "target_pain_point": "<the specific pain this solves>",
      "perceived_value": "<why audience sees this as valuable>",
      "structure": {
        "sections": [
          {
            "section_title": "<string>",
            "description": "<what this section covers>",
            "key_points": ["<point1>", "<point2>", "<point3>"]
          }
        ],
        "total_pages_estimate": <int>,
        "format": "<PDF|Notion template|Google Doc|Spreadsheet>"
      },
      "linkedin_post_angle": "<how to position this lead magnet in a LinkedIn post>",
      "cta_variations": [
        "<CTA text variation 1>",
        "<CTA text variation 2>",
        "<CTA text variation 3>"
      ],
      "conversion_optimization_tips": ["<tip1>", "<tip2>"]
    }
  ],
  "positioning_strategy": "<how to use these lead magnets in a LinkedIn content strategy>",
  "distribution_playbook": [
    {"channel": "<string>", "tactic": "<string>"}
  ]
}
"""


class LeadMagnetGenerator:
    """Creates LinkedIn-optimized lead magnet concepts with full structure."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    def generate(
        self,
        niche: str | None = None,
        audience: str | None = None,
        pain_points: list[str] | None = None,
        count: int = 5,
    ) -> dict[str, Any]:
        """Generate lead magnet ideas with structure and positioning."""
        niche = niche or self.config.user_niche
        audience = audience or self.config.user_target_audience

        user_prompt = (
            f"Niche: {niche}\n"
            f"Target audience: {audience}\n"
            f"ICP: {self.config.user_icp or 'Not specified'}\n"
        )
        if pain_points:
            user_prompt += f"Key pain points: {', '.join(pain_points)}\n"
        user_prompt += (
            f"\nCreate {count} highly compelling lead magnet concepts optimized "
            "for LinkedIn conversion. Each should be something a professional "
            "would eagerly exchange their email for."
        )

        result = self.llm.chat_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.7,
            max_tokens=5000,
        )

        save_json(result, self.config.output_dir / "lead_magnets", "lead_magnets")
        return result
