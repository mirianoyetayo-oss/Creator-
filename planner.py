"""
Weekly posting planner for YouTube channels.

It reads your video ideas from ideas.csv, gives each idea a posting
date using the days in POSTING_DAYS below, and writes the plan to
schedule.md.

Run it:                      python planner.py
Start on a chosen Monday:    python planner.py --start 2027-01-04
"""

import argparse
import csv
from datetime import date, timedelta

# Which days each channel posts on, for each type of video.
# Change these to match your own plan. The channel and type names
# must match the ones you use in ideas.csv.
POSTING_DAYS = {
    "Coin Chapters": {
        "long": ["Tuesday", "Friday"],
        "short": ["Monday", "Wednesday", "Saturday"],
    },
    "History's Bad Day": {
        "long": ["Sunday"],
    },
}

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def read_ideas(path):
    """Read the ideas file and return a list of ideas.

    Each idea is a dictionary such as
    {"channel": "Coin Chapters", "type": "long", "title": "..."}.
    """
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def next_monday(today):
    """Return the next Monday, or today if today is already a Monday."""
    days_to_wait = (7 - today.weekday()) % 7
    return today + timedelta(days=days_to_wait)


def make_schedule(ideas, start):
    """Give each idea a posting date, starting in the week of `start` (a Monday).

    Ideas keep the order they have in the file. Returns a list of
    (date, idea) pairs, sorted by date.
    """
    schedule = []
    for channel, types in POSTING_DAYS.items():
        for video_type, days in types.items():
            # The ideas for this channel and type, in file order.
            waiting = [i for i in ideas if i["channel"] == channel and i["type"] == video_type]
            # Turn day names into numbers: Monday is 0, Sunday is 6.
            day_numbers = sorted(DAY_NAMES.index(d) for d in days)

            week = 0
            while waiting:
                for day in day_numbers:
                    if not waiting:
                        break
                    post_date = start + timedelta(weeks=week, days=day)
                    schedule.append((post_date, waiting.pop(0)))
                week += 1

    schedule.sort(key=lambda pair: pair[0])
    return schedule


def find_unplanned(ideas):
    """Return the ideas whose channel or type isn't in POSTING_DAYS."""
    return [
        i for i in ideas
        if i["type"] not in POSTING_DAYS.get(i["channel"], {})
    ]


def write_markdown(schedule, path):
    """Write the schedule as a table, one section for each week."""
    lines = ["# Posting schedule"]
    current_week = None
    for post_date, idea in schedule:
        week_start = post_date - timedelta(days=post_date.weekday())
        if week_start != current_week:
            current_week = week_start
            lines += [
                "",
                f"## Week of {week_start:%B} {week_start.day}, {week_start.year}",
                "",
                "| Day | Channel | Type | Title |",
                "|---|---|---|---|",
            ]
        title = idea["title"].replace("|", "\\|")
        lines.append(
            f"| {post_date:%a %b} {post_date.day} | {idea['channel']} "
            f"| {idea['type'].capitalize()} | {title} |"
        )
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Plan when to post your video ideas.")
    parser.add_argument("--ideas", default="ideas.csv", help="your ideas file (default: ideas.csv)")
    parser.add_argument("--start", help="first Monday of the plan, like 2027-01-04 (default: next Monday)")
    parser.add_argument("--out", default="schedule.md", help="where to save the plan (default: schedule.md)")
    args = parser.parse_args()

    if args.start:
        start = date.fromisoformat(args.start)
        if start.weekday() != 0:
            start = next_monday(start)
            print(f"That date isn't a Monday, so the plan starts on Monday {start}.")
    else:
        start = next_monday(date.today())

    ideas = read_ideas(args.ideas)
    schedule = make_schedule(ideas, start)
    write_markdown(schedule, args.out)

    for post_date, idea in schedule:
        print(f"{post_date:%a %Y-%m-%d}  {idea['channel']:<18}  {idea['type']:<5}  {idea['title']}")
    print(f"\nPlanned {len(schedule)} videos. Saved to {args.out}.")

    for idea in find_unplanned(ideas):
        print(f"Not planned (no posting days set): {idea['channel']} / {idea['type']} / {idea['title']}")


if __name__ == "__main__":
    main()
