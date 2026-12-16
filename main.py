"""Snooze-excuse entry: emit one short line, nothing else.

The bounty gate wants a single line between 1 and 120 characters.
This script holds that line, sanity-checks it before touching disk,
and drops it where the grader looks, with a local fallback folder
for machines where the root-level output directory is off limits.
"""

import os
import sys

# The excuse itself. Kept on one source line on purpose: what you
# read here is byte-for-byte what lands in the output file, so the
# character budget is easy to judge at a glance.
EXCUSE = "My alarm started snitching mid-heist, so I snoozed it — no getaway driver ditches the crew for a 9am standup."

MIN_CHARS = 1
MAX_CHARS = 120


def problems_with(text):
    """Return a list of gate violations in *text* (empty means clean)."""
    found = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "length %d is outside the %d-%d window"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    # splitlines() catches \n, \r, and friends in one sweep; a lone
    # line must come back as exactly one piece.
    if len(text.splitlines()) != 1:
        found.append("text spans more than one line")
    if text.strip() == "":
        found.append("text is blank apart from whitespace")
    return found


def candidate_paths():
    """Yield output locations in order of preference."""
    yield os.path.join(os.sep, "output", "entry.txt")
    yield os.path.join("output", "entry.txt")


def save(text):
    """Write *text* to the first candidate that accepts it.

    Returns the path used. If every candidate refuses, the collected
    OS errors are bundled into one RuntimeError so the failure is
    diagnosable instead of silent.
    """
    failures = []
    for path in candidate_paths():
        folder = os.path.dirname(path)
        try:
            os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError as err:
            failures.append("%s (%s)" % (path, err))
            continue
        return path
    raise RuntimeError("no writable output path: " + "; ".join(failures))


def run():
    issues = problems_with(EXCUSE)
    if issues:
        for issue in issues:
            print("invalid excuse: " + issue, file=sys.stderr)
        return 1
    destination = save(EXCUSE)
    print("saved %d chars -> %s" % (len(EXCUSE), destination))
    return 0


if __name__ == "__main__":
    sys.exit(run())
