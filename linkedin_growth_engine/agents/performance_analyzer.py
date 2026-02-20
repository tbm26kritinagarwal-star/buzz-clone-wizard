"""Performance Analysis Agent.

Analyzes LinkedIn post performance data to identify patterns in hooks,
topics, and formats, and recommends optimization actions.
"""

from __future__ import annotations

import logging
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.utils.llm_client import LLMClient
from linkedin_growth_engine.utils.file_io import save_json, load_json

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """\
You are a LinkedIn analytics expert who helps creators and professionals
optimize their content performance. Given a set of LinkedIn posts with
engagement data, perform a thorough analysis to identify winning patterns
and recommend improvements.

Respond ONLY with valid JSON matching this schema:

{
  "summary": {
    "total_posts_analyzed": <int>,
    "avg_reactions": <float>,
    "avg_comments": <float>,
    "top_performer_threshold": "<how you defined 'top' posts>",
    "overall_trend": "<improving|stable|declining>"
  },
  "hook_analysis": {
    "best_performing_hook_styles": [
      {"style": "<string>", "avg_engagement": <float>, "example": "<string>"}
    ],
    "worst_performing_hook_styles": [
      {"style": "<string>", "avg_engagement": <float>, "improvement_tip": "<string>"}
    ]
  },
  "topic_analysis": {
    "top_topics": [
      {"topic": "<string>", "avg_engagement": <float>, "post_count": <int>}
    ],
    "underperforming_topics": [
      {"topic": "<string>", "avg_engagement": <float>, "recommendation": "<string>"}
    ],
    "untapped_topics": ["<topic1>", "<topic2>"]
  },
  "format_analysis": {
    "best_formats": [
      {"format": "<string>", "avg_engagement": <float>, "recommendation": "<string>"}
    ],
    "optimal_post_length": "<string>",
    "cta_effectiveness": "<string>"
  },
  "top_posts": [
    {
      "post_snippet": "<first 100 chars>",
      "engagement": {"reactions": <int>, "comments": <int>},
      "why_it_worked": "<string>"
    }
  ],
  "patterns_identified": [
    {"pattern": "<string>", "evidence": "<string>", "actionable_insight": "<string>"}
  ],
  "optimization_recommendations": [
    {
      "recommendation": "<string>",
      "priority": "<high|medium|low>",
      "expected_impact": "<string>",
      "implementation": "<how to act on this>"
    }
  ],
  "content_calendar_adjustments": [
    {"adjustment": "<string>", "rationale": "<string>"}
  ]
}
"""


class PerformanceAnalyzer:
    """Analyzes LinkedIn post performance and identifies optimization opportunities."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    def analyze(self, posts: list[dict[str, Any]]) -> dict[str, Any]:
        """Analyze a list of posts with engagement data.

        Each post dict should have:
          - text: str (the post content)
          - reactions: int
          - comments: int
          - date: str (optional)
          - impressions: int (optional)
        """
        posts_text = self._format_posts(posts)

        user_prompt = (
            f"Niche: {self.config.user_niche}\n"
            f"Audience: {self.config.user_target_audience}\n"
            f"Goals: {', '.join(self.config.user_goals) if self.config.user_goals else 'Grow authority and generate leads'}\n\n"
            f"Here are {len(posts)} LinkedIn posts with engagement data:\n\n"
            f"{posts_text}\n\n"
            "Provide a comprehensive performance analysis with patterns, "
            "insights, and optimization recommendations."
        )

        result = self.llm.chat_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.4,
            max_tokens=5000,
        )

        save_json(
            result,
            self.config.output_dir / "performance",
            "performance_analysis",
        )
        return result

    def analyze_from_file(self, posts_file: str) -> dict[str, Any]:
        """Load posts from a JSON file and analyze."""
        from pathlib import Path

        posts = load_json(Path(posts_file))
        if isinstance(posts, dict):
            posts = posts.get("posts", [])
        return self.analyze(posts)

    def _format_posts(self, posts: list[dict[str, Any]]) -> str:
        lines = []
        for i, post in enumerate(posts, 1):
            lines.append(f"=== Post {i} ===")
            if "date" in post:
                lines.append(f"Date: {post['date']}")
            lines.append(f"Text: {post.get('text', 'N/A')[:500]}")
            lines.append(f"Reactions: {post.get('reactions', 'N/A')}")
            lines.append(f"Comments: {post.get('comments', 'N/A')}")
            if "impressions" in post:
                lines.append(f"Impressions: {post['impressions']}")
            lines.append("")
        return "\n".join(lines)
