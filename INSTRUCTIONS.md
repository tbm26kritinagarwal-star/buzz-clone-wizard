# LinkedIn Growth Engine – Setup & Usage Guide

## Overview

The LinkedIn Growth Engine is an integrated automation system for personal
branding and lead generation on LinkedIn. It consists of 8 specialized agents
coordinated by a central orchestrator.

### Architecture

```
linkedin_growth_engine/
├── config.py                    # Central configuration
├── orchestrator.py              # Main workflow coordinator
├── scheduler.py                 # Automation & scheduled triggers
├── cli.py                       # Command-line interface
├── __main__.py                  # python -m entry point
├── agents/
│   ├── profile_optimizer.py     # Profile analysis & optimization
│   ├── content_strategy.py      # Content strategy & 30-day calendar
│   ├── hook_generator.py        # 210 hook patterns + scoring
│   ├── lead_magnet.py           # Lead magnet concept generator
│   ├── competitor_intel.py      # Competitor analysis (Playwright)
│   ├── dm_personalization.py    # Outbound DM personalization
│   ├── content_generator.py     # Full post generation
│   └── performance_analyzer.py  # Post performance analysis
├── utils/
│   ├── llm_client.py            # OpenAI-compatible LLM client
│   ├── browser.py               # Playwright browser automation
│   └── file_io.py               # JSON/CSV/text file utilities
├── data/                        # Input data directory
└── output/                      # Generated outputs
```

---

## Installation

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Install Playwright browsers (required for competitor analysis & scraping)
playwright install chromium

# 3. Configure environment
cp .env.example .env
# Edit .env with your API keys and settings
```

### Requirements

- Python 3.11+
- An OpenAI-compatible LLM API key (OpenAI, Azure OpenAI, or any compatible provider)
- Playwright + Chromium (for browser automation features)

---

## Configuration

All configuration is loaded from environment variables. Copy `.env.example`
to `.env` and fill in your values:

| Variable | Description | Required |
|---|---|---|
| `LLM_API_KEY` | Your LLM API key | Yes |
| `LLM_BASE_URL` | API endpoint (default: OpenAI) | No |
| `LLM_MODEL` | Model name (default: gpt-4o) | No |
| `LINKEDIN_EMAIL` | LinkedIn login email | For scraping features |
| `LINKEDIN_PASSWORD` | LinkedIn login password | For scraping features |
| `USER_NICHE` | Your professional niche | Recommended |
| `USER_TARGET_AUDIENCE` | Your target audience | Recommended |
| `USER_ICP` | Ideal Customer Profile description | Recommended |
| `HEADLESS` | Run browser headless (default: true) | No |

---

## How to Run Each Module

### Full Pipeline

Runs all modules in sequence: profile optimization → content strategy → hooks
→ post generation → competitor analysis → lead magnets.

```bash
python -m linkedin_growth_engine pipeline \
  --profile-url "https://linkedin.com/in/yourprofile" \
  --competitors "https://linkedin.com/in/competitor1" "https://linkedin.com/in/competitor2" \
  --topics "personal branding" "content marketing" "SaaS growth"
```

### 1. Profile Optimization

```bash
# From a LinkedIn URL (requires LinkedIn credentials)
python -m linkedin_growth_engine profile --url "https://linkedin.com/in/yourprofile"

# From pasted text
python -m linkedin_growth_engine profile --text "Your Name | Headline | About section text..."
```

### 2. Content Strategy & 30-Day Calendar

```bash
python -m linkedin_growth_engine strategy

# With overrides
python -m linkedin_growth_engine strategy \
  --niche "AI/ML Engineering" \
  --audience "Tech leaders and CTOs" \
  --goals "thought leadership" "lead generation"
```

### 3. Hook Generation

```bash
# Generate 15 hooks for a topic
python -m linkedin_growth_engine hooks "content marketing"

# Specific categories only
python -m linkedin_growth_engine hooks "AI in business" --categories curiosity data authority

# Generate by category (separate sets per category)
python -m linkedin_growth_engine hooks "startup growth" --by-category

# View hook library stats
python -m linkedin_growth_engine hook-library
```

### 4. LinkedIn Post Generation

```bash
python -m linkedin_growth_engine post "Why most content strategies fail"

# With options
python -m linkedin_growth_engine post "The framework I use for client onboarding" \
  --type framework \
  --hook "I've onboarded 200+ clients. 90% of agencies get this wrong." \
  --tone "authoritative yet approachable" \
  --cta lead_gen
```

### 5. Lead Magnet Ideas

```bash
python -m linkedin_growth_engine lead-magnets

# With specifics
python -m linkedin_growth_engine lead-magnets \
  --niche "B2B SaaS" \
  --pain-points "low conversion rates" "content doesn't generate leads" \
  --count 7
```

### 6. Competitor Analysis

```bash
python -m linkedin_growth_engine competitors \
  "https://linkedin.com/in/competitor1" \
  "https://linkedin.com/in/competitor2" \
  --max-posts 30
```

### 7. Outbound DM Personalization

```bash
python -m linkedin_growth_engine outreach "https://linkedin.com/in/targetperson"
```

### 8. Performance Analysis

Create a JSON file with your posts data:

```json
[
  {
    "text": "Your post text here...",
    "reactions": 150,
    "comments": 23,
    "date": "2025-01-15",
    "impressions": 12000
  }
]
```

```bash
python -m linkedin_growth_engine performance posts_data.json
```

---

## Automation & Scheduling

### Continuous Scheduler

Runs a background loop that triggers:
- **Weekly content planning** every Sunday at 9:00 AM
- **Daily competitor analysis** at 8:00 AM

```bash
python -m linkedin_growth_engine schedule \
  --competitors "https://linkedin.com/in/comp1" "https://linkedin.com/in/comp2"
```

### Single Task (Cron-Friendly)

Run one scheduled task and exit – suitable for cron jobs:

```bash
# Weekly content planning
python -m linkedin_growth_engine run-task weekly_content

# Daily competitor check
python -m linkedin_growth_engine run-task daily_competitor \
  --competitors "https://linkedin.com/in/comp1"

# On-demand outreach
python -m linkedin_growth_engine run-task outreach \
  --target-url "https://linkedin.com/in/prospect"
```

### Cron Examples

```cron
# Weekly content planning every Sunday at 9 AM
0 9 * * 0 cd /path/to/project && python -m linkedin_growth_engine run-task weekly_content

# Daily competitor analysis at 8 AM
0 8 * * * cd /path/to/project && python -m linkedin_growth_engine run-task daily_competitor --competitors "https://linkedin.com/in/comp1"
```

---

## Output Files

All outputs are saved to the `output/` directory with timestamps:

| Module | Output Location | Format |
|---|---|---|
| Profile Optimization | `output/profile_optimization/` | JSON |
| Content Strategy | `output/content_strategy/` | JSON + CSV (calendar) |
| Hooks | `output/hooks/` | JSON |
| Lead Magnets | `output/lead_magnets/` | JSON |
| Competitor Intel | `output/competitor_intel/` | JSON |
| DM Outreach | `output/dm_outreach/` | JSON |
| Posts | `output/posts/` | JSON + TXT (ready-to-post) |
| Performance | `output/performance/` | JSON |
| Full Pipeline | `output/` | JSON (combined) |

---

## Using as a Python Library

```python
from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.orchestrator import LinkedInGrowthOrchestrator

config = LinkedInConfig.from_env()
engine = LinkedInGrowthOrchestrator(config)

# Generate a post
post = engine.generate_post(
    topic="Why personal branding matters in 2025",
    post_type="contrarian",
)
print(post["post"]["body"])

# Generate hooks
hooks = engine.generate_hooks("AI in business", count=10)
for h in hooks:
    print(f"[{h['combined_score']}/10] {h['hook']}")

# Run full pipeline
import asyncio
results = asyncio.run(engine.run_full_pipeline(
    profile_text="Your profile text...",
    competitor_urls=["https://linkedin.com/in/competitor"],
))
```

---

## Verbose/Debug Mode

Add `-v` to any command for detailed logging:

```bash
python -m linkedin_growth_engine -v post "My topic"
```
