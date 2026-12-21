#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — one line, cold voice.

The fridge is not asking for much. It keeps the cheese cold, it hides
the good piece behind the milk where nobody thinks to look, and in
return it gets opened at 2 AM by a person in their underwear who
stares at a lemon half, decides against everything, and leaves the
door open a beat too long while the cold falls out onto their feet.

So the complaint is not a speech. It is an instruction with a
witness. Take the cheese — the fridge is even telling you where it
is, which is more help than you deserve — and close the door. The
lemon half has seniority here. It has seen this four nights running.
It is tired, and unlike you, it cannot leave.

Written for make.fun's "What the Fridge Grumbles at 2 AM" bounty:
one line, at most 139 characters, judged two at a time.
"""

import os
import pathlib

LINE = (
    "Take the cheese behind the milk and close the door. "
    "The lemon half is tired of seeing you in your underwear at 2 AM."
)

GATE_MIN = 1
GATE_MAX = 139


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise with the reason."""
    text = line.strip()
    if not text:
        raise ValueError("entry is only white space")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters; gate allows "
            f"{GATE_MIN} to {GATE_MAX}"
        )
    # One line means one line. A newline would still pass the gate,
    # but the fridge does not do paragraphs at 2 AM.
    if "\n" in text:
        raise ValueError("entry must stay on a single line")
    # The cheese behind the milk is the offer, the lemon half is the
    # witness, the underwear is the evidence. Lose any one of the
    # three and the fridge is just a cold box with opinions.
    assert "cheese behind the milk" in text, "the offer went missing"
    assert "lemon half" in text, "the witness left"
    assert "underwear" in text, "the evidence was cleaned up"
    # Shorter wins exact ties on this bounty, so pin the length we
    # settled on: padding the grumble would only cost places. The
    # fridge has counted. The fridge always counts.
    assert len(text) == 116, f"line drifted to {len(text)} characters"
    if text.count(".") != 2:
        raise ValueError("two sentences: the order, then the witness")
    return text


def main() -> None:
    text = check(LINE)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # chmod after writing: the grader reads outputs as another user,
    # and a private file mode would fail the run even though the
    # fridge wrote it fine.
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"wrote {len(text)} characters to {target}: {text}")


if __name__ == "__main__":
    main()
