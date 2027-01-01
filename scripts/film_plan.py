"""Plan a film production time budget. All elapsed time is supplied by the caller."""

import argparse
import json


FIXED_MINUTES = {"quick": 30, "standard": 120, "professional": 360}
MILESTONES = (
    ("plan_and_test", 10),
    ("full_preview", 45),
    ("review_and_repair", 75),
    ("final_render_and_independent_review", 100),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--mode", required=True, choices=[*FIXED_MINUTES, "extended"])
    parser.add_argument("--hours", type=int, choices=range(12, 25), metavar="12..24",
                        help="Extended mode only. Default 12 hours.")
    parser.add_argument("--duration-seconds", type=int,
                        help="Target film length, independent of production time.")
    parser.add_argument("--elapsed-minutes", type=int, default=0,
                        help="Whole minutes already used, including earlier sessions.")
    args = parser.parse_args()
    if args.elapsed_minutes < 0:
        parser.error("--elapsed-minutes must be nonnegative")
    if args.duration_seconds is not None and args.duration_seconds <= 0:
        parser.error("--duration-seconds must be positive")
    if args.mode == "extended":
        budget = (args.hours or 12) * 60
    else:
        if args.hours is not None:
            parser.error("--hours requires --mode extended")
        budget = FIXED_MINUTES[args.mode]

    # Round cumulative deadlines down so individual phases always sum to the cap.
    phases = []
    start = 0
    for name, percent in MILESTONES:
        end = budget * percent // 100
        phases.append({"name": name, "minutes": end - start, "end_minute": end})
        start = end

    remaining = max(0, budget - args.elapsed_minutes)
    print(json.dumps({
        "mode": args.mode,
        "duration_seconds": args.duration_seconds,
        "budget_minutes": budget,
        "elapsed_minutes": args.elapsed_minutes,
        "remaining_minutes": remaining,
        "action": "continue" if remaining else "stop",
        "phases": phases,
    }, indent=2))


if __name__ == "__main__":
    main()
