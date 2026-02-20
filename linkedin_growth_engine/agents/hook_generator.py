"""Hook Generation Engine.

Contains a library of 200+ LinkedIn hook patterns and generates scored
hook variations for any given topic.
"""

from __future__ import annotations

import logging
import random
from typing import Any

from linkedin_growth_engine.config import LinkedInConfig
from linkedin_growth_engine.utils.llm_client import LLMClient
from linkedin_growth_engine.utils.file_io import save_json

logger = logging.getLogger(__name__)

# =========================================================================== #
# Hook Pattern Library – 210 patterns across 6 categories
# =========================================================================== #

HOOK_PATTERNS: dict[str, list[str]] = {
    "curiosity": [
        "Most people don't realize {topic} is the reason they're stuck.",
        "I spent {timeframe} studying {topic}. Here's what no one talks about:",
        "The hidden truth about {topic} that experts won't share.",
        "What if everything you know about {topic} is wrong?",
        "I discovered something about {topic} that changed my perspective forever.",
        "Nobody is talking about this {topic} trend. But they should be.",
        "There's a secret about {topic} hiding in plain sight.",
        "I asked 100 {audience} about {topic}. The answers shocked me.",
        "Why does nobody talk about the dark side of {topic}?",
        "The one thing about {topic} I wish I knew 5 years ago.",
        "{topic} isn't what you think it is. Let me explain.",
        "Something strange is happening in {topic}. And it matters.",
        "I've been keeping a secret about {topic}. Time to share it.",
        "The question about {topic} nobody is brave enough to ask.",
        "Here's what happens when you actually try {topic}.",
        "This one {topic} insight will change how you work forever.",
        "Everyone is doing {topic} wrong. Here's proof.",
        "The surprising link between {topic} and {related_topic}.",
        "I went down a rabbit hole on {topic}. Here's what I found.",
        "Open this if you've ever struggled with {topic}.",
        "The {topic} myth that's costing you {outcome}.",
        "I just realized why most people fail at {topic}.",
        "What nobody tells you before you start {topic}.",
        "The {topic} conversation we need to be having.",
        "I spent {timeframe} figuring out {topic}. Save yourself the trouble.",
        "Why are we still pretending {topic} works this way?",
        "The real reason {topic} feels so hard.",
        "I found a pattern in {topic} that explains everything.",
        "Stop scrolling if you care about {topic}.",
        "The {topic} cheat code I accidentally discovered.",
        "Here's what {number} hours of {topic} taught me.",
        "This {topic} framework changed everything for me.",
        "The uncomfortable truth about {topic} nobody mentions.",
        "I reverse-engineered {topic}. The results were eye-opening.",
        "What I learned about {topic} from an unexpected source.",
    ],
    "contrarian": [
        "Unpopular opinion: {topic} is overrated.",
        "Stop doing {topic}. It's not working. Here's why.",
        "Hot take: {common_belief} is the worst advice in {industry}.",
        "{topic} is dead. Here's what's replacing it.",
        "I disagree with every guru who says {common_advice}.",
        "The {topic} advice that's actually hurting your career.",
        "Everyone celebrates {topic}. I think it's a trap.",
        "Controversial: {topic} creates more problems than it solves.",
        "{topic} worked in 2020. In {year}, it's a liability.",
        "I stopped {common_practice} and everything improved.",
        "The {topic} industry doesn't want you to know this.",
        "Why I deleted my {topic} and never looked back.",
        "Unpopular opinion: You don't need {topic} to succeed.",
        "I'm going to say what everyone's thinking about {topic}.",
        "The biggest lie in {industry} is that {common_belief}.",
        "{topic} is a scam. And I can prove it.",
        "I used to believe in {topic}. I was wrong. Here's why.",
        "Stop romanticizing {topic}. Here's the reality.",
        "The {topic} advice that sounds smart but is actually terrible.",
        "Hot take: The best {professionals} don't do {common_practice}.",
        "I'm tired of {topic} being glorified. Let's talk truth.",
        "Why {common_practice} is the biggest waste of time in {industry}.",
        "Controversial take: {topic} is holding you back.",
        "Everyone praises {topic}. Nobody talks about the downsides.",
        "I broke every rule of {topic}. Here's what happened.",
        "The {topic} strategy everyone follows is fundamentally flawed.",
        "{common_advice}? Terrible advice. Here's what actually works.",
        "Unpopular opinion: {topic} success is mostly luck.",
        "I'm going against the grain on {topic}.",
        "The emperor has no clothes: {topic} edition.",
        "Why the most popular {topic} advice is dead wrong.",
        "I ditched {common_practice} 6 months ago. Best decision ever.",
        "The {topic} echo chamber is real. Break free.",
        "What if {common_belief} was never true?",
        "No one wants to hear this about {topic}, but...",
    ],
    "authority": [
        "After {years} years in {industry}, here's what actually matters.",
        "I've helped {number}+ {audience} with {topic}. The #1 pattern I see:",
        "Building {achievement} taught me {number} lessons about {topic}.",
        "I've reviewed {number}+ {items}. Here's what the best ones have in common.",
        "As someone who's {credential}, I can tell you {insight}.",
        "In {years} years of {activity}, I've learned that {topic} comes down to this:",
        "I've generated ${amount} using {topic}. Here's the playbook.",
        "After working with {number}+ {clients}, the biggest mistake is {mistake}.",
        "I've been doing {topic} since {year}. Here's what's changed.",
        "My {number}-step framework for {topic} (used by {number}+ {audience}).",
        "The system I built to {achievement} in {timeframe}.",
        "{number} lessons from {years} years of {topic}.",
        "I grew {metric} from {start} to {end}. Here's the exact process.",
        "The framework I teach every {audience} about {topic}.",
        "After coaching {number}+ {audience}, here's the truth about {topic}.",
        "I've invested ${amount} learning about {topic}. Key takeaways:",
        "My {topic} playbook (stolen from the best in {industry}).",
        "The {number} mistakes I see {audience} make with {topic} every day.",
        "I built a {result} {thing}. Here's what I'd do differently.",
        "After {number} {items}, here's what actually moves the needle in {topic}.",
        "The exact {topic} strategy that got me {result}.",
        "{years} years. {number} {items}. {number} lessons. Thread:",
        "I've tested every {topic} strategy. Only {number} work.",
        "What {years} years of {topic} failures taught me about success.",
        "The cheat sheet I wish I had when I started {topic}.",
        "Here's the {topic} advice I give to every {audience} I mentor.",
        "I spent ${amount} on {topic}. What was worth it (and what wasn't).",
        "My honest review of {topic} after {timeframe} of experience.",
        "The {number} principles I live by when it comes to {topic}.",
        "I studied {number} top {professionals}. They all do these {number} things.",
        "The {topic} hierarchy most {audience} get backwards.",
        "I trained {number}+ {audience} on {topic}. The common thread:",
        "My unconventional {topic} framework that gets {result}.",
        "After {achievement}, I distilled {topic} into {number} rules.",
        "The {topic} masterclass I wish existed when I started.",
    ],
    "story": [
        "2 years ago, I was {situation}. Today, I {current_state}. Here's what happened:",
        "I got fired. It was the best thing that ever happened to me.",
        "A stranger on LinkedIn sent me a message that changed my career.",
        "I failed at {topic} {number} times before it clicked.",
        "The worst day of my career taught me the most important lesson about {topic}.",
        "I almost quit {topic} last year. Here's why I didn't.",
        "A conversation with {person} completely changed how I think about {topic}.",
        "I went from {start_state} to {end_state} in {timeframe}. Here's the journey.",
        "The moment I realized everything I knew about {topic} was wrong.",
        "My biggest {topic} failure (and what it taught me).",
        "3 years ago I couldn't {skill}. Now I {achievement}.",
        "I was rejected {number} times. Then this happened.",
        "The email that changed my life (and my approach to {topic}).",
        "I spent {timeframe} doing {activity}. It transformed my {outcome}.",
        "My mentor told me something about {topic} I'll never forget.",
        "The day I decided to stop {old_behavior} and start {new_behavior}.",
        "I went from zero to {achievement} with one simple shift.",
        "A client asked me a question about {topic} that stumped me. Here's what I learned.",
        "I woke up one morning and realized {insight} about {topic}.",
        "The call that changed everything about how I approach {topic}.",
        "6 months ago I made a bet on {topic}. Here's how it played out.",
        "My journey from {start} to {end} in one LinkedIn post.",
        "I took a risk on {topic} when everyone said don't. Here's what happened.",
        "The feedback I received that hurt—but changed my {topic} approach forever.",
        "A random conversation at {event} gave me my biggest {topic} breakthrough.",
        "I burned out from {activity}. Here's how I rebuilt.",
        "The project that failed spectacularly and what it taught me about {topic}.",
        "When I was starting out in {topic}, I made every mistake possible.",
        "I lost {something} because of {mistake}. Never again.",
        "They told me {discouragement}. I did it anyway.",
        "My first {topic} attempt was embarrassing. My {number}th was remarkable.",
        "The {topic} decision I agonized over for months (and what I chose).",
        "A year ago I posted my first LinkedIn post about {topic}. Since then...",
        "I said no to {opportunity} to pursue {topic}. Best decision ever.",
        "The unexpected lesson I learned about {topic} from {unlikely_source}.",
    ],
    "data": [
        "{percentage}% of {audience} fail at {topic}. Here's the fix.",
        "I analyzed {number} {items}. {number} key findings:",
        "The data is clear: {topic} is {trending_direction}. Here are the numbers.",
        "New research shows {finding} about {topic}. This changes everything.",
        "Only {percentage}% of {audience} do {practice}. That's why they win.",
        "I tracked my {metric} for {timeframe}. The results surprised me.",
        "{number} in {number} {audience} don't know about {topic}. Do you?",
        "According to {source}, {statistic}. Here's what it means for {audience}.",
        "I ran an experiment on {topic}. Day 1 vs Day 30:",
        "The numbers don't lie: {topic} is {insight}.",
        "{metric} increased by {percentage}% when I changed {variable}.",
        "I surveyed {number} {audience} about {topic}. Top finding:",
        "The ROI of {topic}: {number}x. Here's the breakdown.",
        "Case study: How {entity} achieved {result} with {topic}.",
        "{number} data points. {number} months. {number} conclusions about {topic}.",
        "The {topic} benchmark report every {audience} should read.",
        "My {topic} results: Before vs After (with real numbers).",
        "Why {percentage}% of {topic} efforts fail (backed by data).",
        "I A/B tested {number} {items}. Clear winner:",
        "The correlation between {metric_a} and {metric_b} is staggering.",
        "Research from {source} confirms what I've seen in {topic}.",
        "I measured every {metric} for {timeframe}. The pattern is clear.",
        "{topic} by the numbers: What {year}'s data tells us.",
        "Breaking down the {topic} funnel: Where {percentage}% drop off.",
        "The compound effect of {topic}: {timeframe} of data.",
        "My {topic} dashboard shows something interesting this month.",
        "Benchmark data: Where do you stand on {topic}?",
        "The {topic} metrics that actually matter (hint: not {vanity_metric}).",
        "I collected {timeframe} of {topic} data. {number} actionable insights:",
        "Statistical proof that {practice} works better than {alternative}.",
        "The {topic} gap: what the data reveals about {audience}.",
        "{number} graphs that explain the state of {topic} right now.",
        "My {topic} experiment: {timeframe} data, {number} lessons.",
        "The hidden metric in {topic} that predicts {outcome}.",
        "Here's what {number} {items} of data revealed about {topic}.",
    ],
    "pain": [
        "Struggling with {topic}? You're not alone. Here's the way out.",
        "If {topic} feels impossible right now, read this.",
        "The reason you're stuck with {topic} isn't what you think.",
        "Tired of {pain_point}? Here's what's actually going on.",
        "You're not bad at {topic}. You're using the wrong approach.",
        "Stop blaming yourself for {pain_point}. The system is broken.",
        "If you've ever felt like a fraud in {industry}, read this.",
        "{topic} shouldn't be this hard. Here's a better way.",
        "The {number} reasons your {topic} isn't working (and how to fix each one).",
        "Feeling overwhelmed by {topic}? Start here.",
        "You're doing everything right with {topic}. Except this one thing.",
        "Why {topic} feels harder for you than everyone else.",
        "The {topic} plateau is real. Here's how to break through.",
        "If you're burnt out on {topic}, this post is for you.",
        "Nobody prepares you for how hard {topic} actually is.",
        "The frustrating truth about {topic} nobody admits.",
        "Your {topic} problem isn't {obvious_cause}. It's {real_cause}.",
        "Overwhelmed by {topic} advice? Ignore all of it except this.",
        "If {topic} makes you want to quit, you need this framework.",
        "The silent struggle of {audience} dealing with {pain_point}.",
        "Why everything you've tried for {topic} hasn't worked yet.",
        "Stuck at {level} in {topic}? Here's the unlock.",
        "The {topic} advice that keeps {audience} stuck (and what to do instead).",
        "If you're spending {timeframe} on {topic} with no results, read this.",
        "The cycle of {pain_point} in {topic} and how to break it.",
        "You don't need more {thing}. You need better {topic}.",
        "What nobody tells {audience} about the {topic} struggle.",
        "If {topic} is draining your energy, try this instead.",
        "The real blocker in your {topic} journey isn't lack of {thing}.",
        "Every {audience} hits this wall with {topic}. Here's how to climb it.",
        "Drowning in {topic} information? Here's your lifeline.",
        "The {topic} mistake that keeps {audience} up at night.",
        "Why {topic} gets harder before it gets easier.",
        "The {topic} trap most {audience} fall into (and never escape).",
        "If you've ever wanted to give up on {topic}, bookmark this.",
    ],
}

# Flatten count for reference
TOTAL_PATTERNS = sum(len(v) for v in HOOK_PATTERNS.values())


SCORING_SYSTEM_PROMPT = """\
You are a LinkedIn content virality expert. Given a topic and a set of hook
variations, score each one on two axes (1-10):

1. **Virality Potential** – How likely is this hook to stop the scroll, earn
   reactions, comments, and shares?
2. **Relevance** – How well does this hook fit the given topic and audience?

Respond ONLY with valid JSON – an array of objects:
[
  {
    "hook": "<the hook text>",
    "virality_score": <1-10>,
    "relevance_score": <1-10>,
    "combined_score": <1-10>,
    "reasoning": "<1 sentence>"
  }
]
Sort by combined_score descending.
"""


class HookGenerator:
    """Generates and scores LinkedIn hooks from a 210-pattern library."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self.llm = LLMClient(config)

    @property
    def pattern_count(self) -> int:
        return TOTAL_PATTERNS

    @property
    def categories(self) -> list[str]:
        return list(HOOK_PATTERNS.keys())

    def get_patterns(self, category: str | None = None) -> dict[str, list[str]]:
        """Return hook patterns, optionally filtered by category."""
        if category:
            return {category: HOOK_PATTERNS.get(category, [])}
        return HOOK_PATTERNS

    def generate_hooks(
        self,
        topic: str,
        audience: str = "",
        categories: list[str] | None = None,
        count: int = 15,
    ) -> list[dict[str, Any]]:
        """Generate hook variations for a topic using the pattern library, then score them."""
        cats = categories or list(HOOK_PATTERNS.keys())

        # Sample patterns from requested categories
        sampled_patterns: list[str] = []
        for cat in cats:
            patterns = HOOK_PATTERNS.get(cat, [])
            sample_size = min(5, len(patterns))
            sampled_patterns.extend(random.sample(patterns, sample_size))

        user_prompt = (
            f"Topic: {topic}\n"
            f"Audience: {audience or self.config.user_target_audience or 'Professional LinkedIn audience'}\n"
            f"Niche: {self.config.user_niche or 'General'}\n\n"
            "Here are hook PATTERNS (templates) to inspire your variations:\n\n"
            + "\n".join(f"- {p}" for p in sampled_patterns)
            + f"\n\nGenerate exactly {count} unique, complete hook variations for the topic above. "
            "Fill in all template variables with specific, compelling text. "
            "Make each hook scroll-stopping and relevant to the topic. "
            "Then score each hook for virality and relevance."
        )

        result = self.llm.chat_json(
            system_prompt=SCORING_SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.8,
        )

        if isinstance(result, list):
            hooks = result
        else:
            hooks = result.get("hooks", result.get("results", []))

        save_json(hooks, self.config.output_dir / "hooks", f"hooks_{_slugify(topic)}")
        return hooks

    def generate_hooks_by_category(
        self, topic: str, audience: str = ""
    ) -> dict[str, list[dict[str, Any]]]:
        """Generate hooks for each category separately."""
        all_hooks: dict[str, list[dict[str, Any]]] = {}
        for cat in HOOK_PATTERNS:
            all_hooks[cat] = self.generate_hooks(
                topic=topic,
                audience=audience,
                categories=[cat],
                count=5,
            )
        save_json(all_hooks, self.config.output_dir / "hooks", f"hooks_by_cat_{_slugify(topic)}")
        return all_hooks


def _slugify(text: str) -> str:
    return "".join(c if c.isalnum() else "_" for c in text.lower())[:40]
