"""LinkedIn Content Generator.

Generates full LinkedIn posts using selected hooks, storytelling frameworks,
authority positioning, and CTAs. Supports multiple post types.
"""

from __future__ import annotations

import logging
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.utils.llm_client import LLMClient
from linkedin_growth_engine.utils.file_io import save_json, save_text

logger = logging.getLogger(__name__)

POST_TYPES = [
    "educational",
    "contrarian",
    "story",
    "authority",
    "list",
    "lead_generation",
    "engagement",
    "case_study",
    "framework",
    "behind_the_scenes",
]

SYSTEM_PROMPT = """\
You are a top-tier LinkedIn ghostwriter who creates viral, high-engagement
LinkedIn posts. You understand LinkedIn's algorithm, formatting best practices,
and what makes professionals stop scrolling.

Writing rules:
- Use short paragraphs (1-2 sentences max)
- Add line breaks for readability
- Start with a scroll-stopping hook
- Use storytelling where appropriate
- End with a clear CTA (comment, share, follow, DM, link)
- Keep posts between 150-300 words (LinkedIn sweet spot)
- Use "you" language to address the reader directly
- No hashtags in the first line
- Add 3-5 relevant hashtags at the very end
- Make it feel authentic and human, not corporate

Respond ONLY with valid JSON matching this schema:

{
  "post": {
    "hook": "<the opening hook line>",
    "body": "<the full formatted post text including hook>",
    "cta": "<the call-to-action line>",
    "hashtags": ["#tag1", "#tag2", "#tag3"],
    "post_type": "<string>",
    "estimated_read_time": "<string>",
    "word_count": <int>
  },
  "variations": [
    {
      "variation_name": "<e.g. 'shorter version', 'more personal', 'stronger CTA'>",
      "body": "<full formatted alternative post>"
    }
  ],
  "posting_tips": {
    "best_time_to_post": "<string>",
    "engagement_strategy": "<what to do in first hour after posting>",
    "comment_prompt": "<suggested first comment to boost engagement>"
  }
}
"""


class ContentGenerator:
    """Generates full, formatted LinkedIn posts ready to publish."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    @property
    def supported_post_types(self) -> list[str]:
        return POST_TYPES

    def generate(
        self,
        topic: str,
        post_type: str = "educational",
        hook: str | None = None,
        audience: str | None = None,
        tone: str = "professional yet conversational",
        cta_type: str = "engagement",
        additional_context: str = "",
    ) -> dict[str, Any]:
        """Generate a single LinkedIn post.

        Args:
            topic: The subject of the post.
            post_type: One of the supported post types.
            hook: Optional pre-selected hook to use as the opener.
            audience: Target audience (falls back to config).
            tone: Desired writing tone.
            cta_type: Type of CTA – engagement, lead_gen, follow, dm.
            additional_context: Extra instructions or context.
        """
        audience = audience or self.config.user_target_audience

        user_prompt = (
            f"Topic: {topic}\n"
            f"Post type: {post_type}\n"
            f"Target audience: {audience}\n"
            f"Niche: {self.config.user_niche}\n"
            f"Tone: {tone}\n"
            f"CTA type: {cta_type}\n"
        )
        if hook:
            user_prompt += f"Use this opening hook: {hook}\n"
        if additional_context:
            user_prompt += f"Additional context: {additional_context}\n"

        user_prompt += (
            "\nWrite a high-quality, viral LinkedIn post. Include 2 "
            "variations (different angles or lengths). Provide posting tips."
        )

        result = self.llm.chat_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.8,
        )

        # Save structured output
        save_json(
            result,
            self.config.output_dir / "posts",
            f"post_{post_type}_{_slugify(topic)}",
        )

        # Also save the raw post text for easy copy-paste
        if isinstance(result, dict) and "post" in result:
            body = result["post"].get("body", "")
            save_text(
                body,
                self.config.output_dir / "posts",
                f"post_text_{_slugify(topic)}",
            )

        return result

    def generate_batch(
        self,
        topics_and_types: list[dict[str, str]],
        audience: str | None = None,
    ) -> list[dict[str, Any]]:
        """Generate multiple posts at once.

        Args:
            topics_and_types: List of dicts with 'topic' and optional 'post_type' keys.
            audience: Shared target audience.
        """
        results = []
        for item in topics_and_types:
            result = self.generate(
                topic=item["topic"],
                post_type=item.get("post_type", "educational"),
                audience=audience,
                hook=item.get("hook"),
            )
            results.append(result)
        return results


def _slugify(text: str) -> str:
    return "".join(c if c.isalnum() else "_" for c in text.lower())[:40]
