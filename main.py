"""Write the funniest one-line excuse for hitting snooze."""

from pathlib import Path

LINE = (
    "My alarm tried to snitch mid-heist, so I snoozed it — no getaway "
    "driver ditches the crew for a 9 a.m. standup."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
        except OSError:
            continue
        print(f"wrote {len(LINE)} characters to {target}")
        return
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
