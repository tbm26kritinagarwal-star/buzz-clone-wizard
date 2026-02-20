"""Configuration management for LinkedIn Growth Engine."""

import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class LinkedInConfig:
    """Central configuration for all agents and modules."""

    # LinkedIn credentials (for Playwright automation)
    linkedin_email: str = ""
    linkedin_password: str = ""

    # OpenAI-compatible LLM settings (users can plug in any provider)
    llm_api_key: str = ""
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o"
    llm_temperature: float = 0.7
    llm_max_tokens: int = 4096

    # Output directories
    output_dir: Path = Path("output")
    data_dir: Path = Path("data")

    # Scheduler settings
    content_plan_day: str = "sunday"  # Day of week for weekly content planning
    competitor_analysis_hour: int = 8  # Hour (24h) for daily competitor analysis

    # Browser automation settings
    headless: bool = True
    browser_timeout: int = 30000  # ms
    page_load_wait: float = 3.0  # seconds to wait after page load

    # Rate limiting
    request_delay_min: float = 2.0  # min seconds between LinkedIn requests
    request_delay_max: float = 5.0  # max seconds between LinkedIn requests

    # User profile context
    user_niche: str = ""
    user_goals: list[str] = field(default_factory=list)
    user_target_audience: str = ""
    user_icp: str = ""  # Ideal Customer Profile description

    def __post_init__(self) -> None:
        self.output_dir = Path(self.output_dir)
        self.data_dir = Path(self.data_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.data_dir.mkdir(parents=True, exist_ok=True)

    @classmethod
    def from_env(cls) -> "LinkedInConfig":
        """Load configuration from environment variables."""
        return cls(
            linkedin_email=os.getenv("LINKEDIN_EMAIL", ""),
            linkedin_password=os.getenv("LINKEDIN_PASSWORD", ""),
            llm_api_key=os.getenv("LLM_API_KEY", os.getenv("OPENAI_API_KEY", "")),
            llm_base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
            llm_model=os.getenv("LLM_MODEL", "gpt-4o"),
            llm_temperature=float(os.getenv("LLM_TEMPERATURE", "0.7")),
            llm_max_tokens=int(os.getenv("LLM_MAX_TOKENS", "4096")),
            output_dir=Path(os.getenv("OUTPUT_DIR", "output")),
            data_dir=Path(os.getenv("DATA_DIR", "data")),
            headless=os.getenv("HEADLESS", "true").lower() == "true",
            user_niche=os.getenv("USER_NICHE", ""),
            user_target_audience=os.getenv("USER_TARGET_AUDIENCE", ""),
            user_icp=os.getenv("USER_ICP", ""),
        )
