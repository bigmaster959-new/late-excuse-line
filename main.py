"""One line: the funniest excuse for being late to work.

The joke is a tiny diplomatic failure. The alarm clock and the
sleeper negotiate like two nations, agree on five minutes, and
the sleeper breaks the treaty at once -- which is exactly what
every snooze-button veteran has done, dressed up as statecraft.
It is short enough to say to a manager with a straight face.
"""

from pathlib import Path

# Beat one opens with the apology a manager actually hears, then
# promotes the alarm clock from appliance to negotiating partner.
APOLOGY = "Sorry I'm late"
NEGOTIATION = "my alarm and I negotiated a five-minute ceasefire"

# Beat two is the betrayal: the treaty language makes five stolen
# minutes sound like an international incident, and the speaker
# cheerfully confesses to being the aggressor.
BETRAYAL = "and I immediately violated the treaty"


def assemble_entry():
    """Join the beats into one sentence a person could say aloud."""
    return f"{APOLOGY} — {NEGOTIATION}, {BETRAYAL}."


def check_entry(text):
    """Refuse anything outside the one-line, 140-character gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.startswith("Sorry"):
        raise ValueError("entry must open as an apology to the boss")
    if "ceasefire" not in text or "treaty" not in text:
        raise ValueError("both halves of the treaty joke must survive")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
