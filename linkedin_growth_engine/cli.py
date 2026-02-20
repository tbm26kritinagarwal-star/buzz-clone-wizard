"""CLI entry point for LinkedIn Growth Engine.

Usage:
    python -m linkedin_growth_engine.cli <command> [options]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import sys
from pathlib import Path

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.orchestrator import LinkedInGrowthOrchestrator
from linkedin_growth_engine.scheduler import GrowthScheduler


def setup_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="linkedin-growth-engine",
        description="LinkedIn Growth Engine – Integrated personal branding & lead generation system",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")

    sub = parser.add_subparsers(dest="command", help="Available commands")

    # ---- full-pipeline ----
    p_pipe = sub.add_parser("pipeline", help="Run the full growth pipeline")
    p_pipe.add_argument("--profile-url", help="LinkedIn profile URL to optimize")
    p_pipe.add_argument("--profile-text", help="Pasted profile text to optimize")
    p_pipe.add_argument("--competitors", nargs="*", help="Competitor LinkedIn profile URLs")
    p_pipe.add_argument("--topics", nargs="*", help="Priority topics for hook generation")

    # ---- profile ----
    p_prof = sub.add_parser("profile", help="Optimize a LinkedIn profile")
    p_prof.add_argument("--url", help="LinkedIn profile URL")
    p_prof.add_argument("--text", help="Pasted profile text")

    # ---- strategy ----
    p_strat = sub.add_parser("strategy", help="Generate content strategy & 30-day calendar")
    p_strat.add_argument("--niche", help="Override niche")
    p_strat.add_argument("--audience", help="Override target audience")
    p_strat.add_argument("--goals", nargs="*", help="Override goals")

    # ---- hooks ----
    p_hooks = sub.add_parser("hooks", help="Generate hooks for a topic")
    p_hooks.add_argument("topic", help="Topic to generate hooks for")
    p_hooks.add_argument("--count", type=int, default=15, help="Number of hooks")
    p_hooks.add_argument(
        "--categories",
        nargs="*",
        choices=["curiosity", "contrarian", "authority", "story", "data", "pain"],
        help="Hook categories to use",
    )
    p_hooks.add_argument("--by-category", action="store_true", help="Generate separately per category")

    # ---- post ----
    p_post = sub.add_parser("post", help="Generate a LinkedIn post")
    p_post.add_argument("topic", help="Post topic")
    p_post.add_argument(
        "--type",
        dest="post_type",
        default="educational",
        choices=[
            "educational", "contrarian", "story", "authority",
            "list", "lead_generation", "engagement", "case_study",
            "framework", "behind_the_scenes",
        ],
        help="Post type",
    )
    p_post.add_argument("--hook", help="Pre-selected hook to use")
    p_post.add_argument("--tone", default="professional yet conversational")
    p_post.add_argument("--cta", default="engagement", help="CTA type: engagement, lead_gen, follow, dm")

    # ---- lead-magnets ----
    p_lm = sub.add_parser("lead-magnets", help="Generate lead magnet ideas")
    p_lm.add_argument("--niche", help="Override niche")
    p_lm.add_argument("--audience", help="Override audience")
    p_lm.add_argument("--pain-points", nargs="*", help="Audience pain points")
    p_lm.add_argument("--count", type=int, default=5)

    # ---- competitors ----
    p_comp = sub.add_parser("competitors", help="Analyze competitor profiles")
    p_comp.add_argument("urls", nargs="+", help="Competitor LinkedIn profile URLs")
    p_comp.add_argument("--max-posts", type=int, default=20)

    # ---- outreach ----
    p_dm = sub.add_parser("outreach", help="Generate personalized DM outreach")
    p_dm.add_argument("target_url", help="Target LinkedIn profile URL")

    # ---- performance ----
    p_perf = sub.add_parser("performance", help="Analyze post performance")
    p_perf.add_argument("posts_file", help="JSON file with posts and engagement data")

    # ---- schedule ----
    p_sched = sub.add_parser("schedule", help="Run the automated scheduler")
    p_sched.add_argument("--competitors", nargs="*", help="Competitor URLs for daily analysis")

    # ---- schedule-once ----
    p_once = sub.add_parser("run-task", help="Run a single scheduled task")
    p_once.add_argument(
        "task",
        choices=["weekly_content", "daily_competitor", "outreach"],
        help="Task to run",
    )
    p_once.add_argument("--target-url", help="Target URL (for outreach task)")
    p_once.add_argument("--competitors", nargs="*", help="Competitor URLs (for daily_competitor)")

    # ---- hook-library ----
    sub.add_parser("hook-library", help="Display hook pattern library statistics")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    setup_logging(args.verbose)
    config = LinkedInConfig.from_env()
    orch = LinkedInGrowthOrchestrator(config)

    # Dispatch
    if args.command == "pipeline":
        result = asyncio.run(
            orch.run_full_pipeline(
                profile_url=args.profile_url,
                profile_text=args.profile_text,
                competitor_urls=args.competitors,
                topics=args.topics,
            )
        )
        _print_result(result)

    elif args.command == "profile":
        if args.url:
            result = asyncio.run(orch.optimize_profile(url=args.url))
        elif args.text:
            result = orch.profile_optimizer.optimize_from_text(args.text)
        else:
            print("Error: provide --url or --text")
            sys.exit(1)
        _print_result(result)

    elif args.command == "strategy":
        result = orch.generate_strategy(
            niche=args.niche,
            audience=args.audience,
            goals=args.goals,
        )
        _print_result(result)

    elif args.command == "hooks":
        if args.by_category:
            result = orch.hook_generator.generate_hooks_by_category(
                topic=args.topic
            )
        else:
            result = orch.generate_hooks(
                topic=args.topic,
                count=args.count,
                categories=args.categories,
            )
        _print_result(result)

    elif args.command == "post":
        result = orch.generate_post(
            topic=args.topic,
            post_type=args.post_type,
            hook=args.hook,
            tone=args.tone,
            cta_type=args.cta,
        )
        _print_result(result)

    elif args.command == "lead-magnets":
        result = orch.generate_lead_magnets(
            niche=args.niche,
            audience=args.audience,
            pain_points=args.pain_points,
            count=args.count,
        )
        _print_result(result)

    elif args.command == "competitors":
        result = asyncio.run(
            orch.analyze_competitors(args.urls, max_posts_per=args.max_posts)
        )
        _print_result(result)

    elif args.command == "outreach":
        result = asyncio.run(orch.personalize_outreach(args.target_url))
        _print_result(result)

    elif args.command == "performance":
        result = orch.performance_analyzer.analyze_from_file(args.posts_file)
        _print_result(result)

    elif args.command == "schedule":
        scheduler = GrowthScheduler(
            config=config,
            competitor_urls=args.competitors,
        )
        asyncio.run(scheduler.run())

    elif args.command == "run-task":
        scheduler = GrowthScheduler(
            config=config,
            competitor_urls=args.competitors or [],
        )
        result = asyncio.run(
            scheduler.run_once(args.task, target_url=args.target_url)
        )
        _print_result(result)

    elif args.command == "hook-library":
        from linkedin_growth_engine.agents.hook_generator import HOOK_PATTERNS, TOTAL_PATTERNS

        print(f"\nLinkedIn Hook Pattern Library")
        print(f"{'=' * 40}")
        print(f"Total patterns: {TOTAL_PATTERNS}\n")
        for cat, patterns in HOOK_PATTERNS.items():
            print(f"  {cat.upper():20s} — {len(patterns)} patterns")
        print(f"\nCategories: {', '.join(HOOK_PATTERNS.keys())}")


def _print_result(result) -> None:
    """Pretty-print a result to stdout."""
    if isinstance(result, (dict, list)):
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    else:
        print(result)


if __name__ == "__main__":
    main()
