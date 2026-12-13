#!/usr/bin/env python3
"""Fate Condensed toolkit: 4dF rolls, the solo oracle, and campaign event tables.

Usage:
  fate.py roll [--skill N] [--mod N] [--opp N] [--label TEXT]
  fate.py oracle --odds {certain,very-unlikely,unlikely,even,likely,very-likely} [--question TEXT]
  fate.py event --campaign NAME --table {list,all,TABLE}
  fate.py campaigns

Dice are always generated here. Never invent or simulate a roll in prose.
"""

import argparse
import json
import pathlib
import random
import sys

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
CAMPAIGN_DIR = SKILL_DIR / "campaigns"

LADDER = {
    8: "Legendary", 7: "Epic", 6: "Fantastic", 5: "Superb", 4: "Great",
    3: "Good", 2: "Fair", 1: "Average", 0: "Mediocre", -1: "Poor", -2: "Terrible",
}

# Oracle odds shift the 4dF sum. "certain" skips the roll entirely.
ODDS_OFFSET = {
    "very-unlikely": -2,
    "unlikely": -1,
    "even": 0,
    "likely": 1,
    "very-likely": 2,
}

SYMBOLS = {-1: "-", 0: "0", 1: "+"}


def ladder_label(score: int) -> str:
    if score >= 8:
        return "Legendary+" if score > 8 else "Legendary"
    if score <= -2:
        return "Terrible-" if score < -2 else "Terrible"
    return LADDER[score]


def roll_4df() -> tuple[list[int], int]:
    dice = [random.choice((-1, 0, 1)) for _ in range(4)]
    return dice, sum(dice)


def format_dice(dice: list[int]) -> str:
    return "[" + ", ".join(SYMBOLS[d] for d in dice) + "]"


def outcome_for(shifts: int) -> str:
    if shifts < 0:
        return "Fail" + (" (may cost a consequence if 3+ short)" if shifts <= -3 else "")
    if shifts == 0:
        return "Tie (succeed at a cost)"
    if shifts < 3:
        return "Succeed"
    return "Succeed with Style (+1 shift for an advantage or free invoke)"


def cmd_roll(args: argparse.Namespace) -> None:
    dice, df_sum = roll_4df()
    total = df_sum + args.skill + args.mod
    header = f"Roll ({args.label}): " if args.label else "Roll: "
    print(
        f"{header}4dF {format_dice(dice)} ({df_sum:+d}) + Skill ({args.skill:+d})"
        f" + Mod ({args.mod:+d}) = {total:+d} ({ladder_label(total)})"
    )
    if args.opp is not None:
        shifts = total - args.opp
        print(
            f"vs. Opposition {args.opp:+d} ({ladder_label(args.opp)}) -> "
            f"Shifts: {shifts:+d} | Outcome: {outcome_for(shifts)}"
        )


def cmd_oracle(args: argparse.Namespace) -> None:
    prefix = f"Question: {args.question}\n" if args.question else ""
    if args.odds == "certain":
        print(prefix + "Oracle (certain): no roll needed -> Yes")
        return
    dice, df_sum = roll_4df()
    offset = ODDS_OFFSET[args.odds]
    score = df_sum + offset
    if score >= 2:
        answer = "Yes, and..."
    elif score == 1:
        answer = "Yes"
    elif score == 0:
        answer = random.choice(("Yes, but...", "No, but..."))
    elif score == -1:
        answer = "No"
    else:
        answer = "No, and..."
    print(
        prefix + f"Oracle ({args.odds}): 4dF {format_dice(dice)} ({df_sum:+d})"
        f" + Odds ({offset:+d}) = {score:+d} -> {answer}"
    )


def load_campaign(name: str) -> dict:
    path = CAMPAIGN_DIR / f"{name}.json"
    if not path.exists():
        available = ", ".join(sorted(p.stem for p in CAMPAIGN_DIR.glob("*.json")))
        sys.exit(f"Unknown campaign '{name}'. Available: {available or 'none'}")
    return json.loads(path.read_text(encoding="utf-8"))


def cmd_event(args: argparse.Namespace) -> None:
    campaign = load_campaign(args.campaign)
    tables = campaign.get("event_tables", {})
    if args.table == "list":
        if not tables:
            print(f"{campaign['name']}: no event tables defined.")
        for name in tables:
            print(f"- {name}")
        return
    names = list(tables) if args.table == "all" else [args.table]
    for name in names:
        if name not in tables:
            sys.exit(f"No table '{name}' in {args.campaign}. Use --table list.")
        print(f"{name} ->", random.choice(tables[name]))


def cmd_campaigns(_: argparse.Namespace) -> None:
    for path in sorted(CAMPAIGN_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        print(f"{path.stem}: {data.get('name', '')} ({data.get('vault', '')})")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Fate Condensed dice, oracle, and event toolkit.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_roll = sub.add_parser("roll", help="Roll 4dF with skill and modifiers.")
    p_roll.add_argument("--skill", type=int, default=0, help="Skill rating (Great = 4).")
    p_roll.add_argument("--mod", type=int, default=0, help="Invokes, stunts, scale, or other bonus.")
    p_roll.add_argument("--opp", type=int, default=None, help="Opposition or difficulty.")
    p_roll.add_argument("--label", default="", help="Short label for the action.")
    p_roll.set_defaults(func=cmd_roll)

    p_oracle = sub.add_parser("oracle", help="Yes/No/And/But oracle for solo play.")
    p_oracle.add_argument("--odds", choices=["certain", *ODDS_OFFSET], default="even")
    p_oracle.add_argument("--question", default="", help="The question being asked.")
    p_oracle.set_defaults(func=cmd_oracle)

    p_event = sub.add_parser("event", help="Roll on a campaign's random event tables.")
    p_event.add_argument("--campaign", required=True, help="Campaign profile name (see 'campaigns').")
    p_event.add_argument("--table", default="list", help="Table name, 'all', or 'list'.")
    p_event.set_defaults(func=cmd_event)

    p_camp = sub.add_parser("campaigns", help="List campaign profiles.")
    p_camp.set_defaults(func=cmd_campaigns)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
