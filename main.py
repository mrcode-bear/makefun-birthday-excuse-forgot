"""One-line excuse for forgetting a birthday.

The joke: the narrator did get a reminder, but dismissed it to stare at a
cake photo, and their brain lazily filed that tiny act of looking at cake
as having genuinely attended the birthday -- emotionally, and with frosting.
It is the classic modern failure: the notification was seen, the intention
was sincere, and somehow that alone was enough for the brain to close the
tab and mark the whole friendship duty as complete.
"""

import os

LINE = (
    "Sorry I missed your birthday — I dismissed the reminder to stare at a "
    "cake photo, and my brain filed that under 'attended, emotionally, "
    "with frosting.'"
)

assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
