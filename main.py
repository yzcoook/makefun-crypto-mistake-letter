"""Write a short letter to a friend after their first crypto mistake.

Running this program writes the letter to /output/entry.txt
(or to $ENTRY_OUTPUT when set, for local runs). The output is fully
deterministic: the same bytes on every run. Standard library only.
"""

import os
from pathlib import Path

LETTER = """Hey \u2014 I heard what happened, and I'm really sorry. That sick feeling in your stomach? I've had it too. It doesn't mean you're stupid or careless. It means you trusted something new before you understood it, and that's how almost everyone starts.

Here's the one thing I'd keep: never put in money you need to live on. If losing it would change your rent, your sleep, or your week, it's too much \u2014 no matter how sure the tip sounded.

You haven't lost your judgment. You paid for a lesson most people pay for sooner or later, and you learned it early, while you can still recover. Take your time. I'm here, and I'm not going anywhere \u2014 call me whenever, even just to vent.

\u2014 Your friend
"""


def main() -> None:
    # The gate requires 1-700 characters of non-whitespace text.
    assert LETTER.strip(), "letter must not be empty or only whitespace"
    assert 1 <= len(LETTER) <= 700, f"letter is {len(LETTER)} chars, must be 1-700"
    out_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
