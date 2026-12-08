#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's (9 December 2026) BTC call to /output/entry.txt.

The call is one committed thesis in two sentences: a direction with a
price target, the single catalyst behind it, and an exact invalidation
level where the call is dead. No hedging, no recap, no second call.

Market read, 8 December 2026 ~08:20 WIB (checked before writing):
BTC trades near $47,000, rebounding from Saturday's $40,875 washout
after a ~25% slide from Tuesday's close. The rebound was sparked by
the Anthropic-OpenAI statement and is running on short-covering;
24h high $48,750, Dec 7 low $45,849, next round resistance $50,000.

Stdlib only, fully deterministic, no network, no randomness.
"""

import os

# --- The call, as one committed thesis -------------------------------------

# Direction and target for tomorrow (9 Dec 2026).
DIRECTION = "higher"
TARGET_USD = 49500

# The single catalyst: what moves BTC inside the next 24 hours, and how.
CATALYST = (
    "short-covering from the Anthropic-OpenAI rebound keeps squeezing "
    "sellers after Saturday's $40,875 washout"
)

# Exact invalidation: a concrete price and a checkable condition.
INVALIDATION_USD = 45800
INVALIDATION = "a daily close below $45,800"

# Reference levels the call is built on (context for the reader, not output).
REFERENCE_LOW_USD = 40875   # Saturday 6 Dec washout low
REFERENCE_HIGH_USD = 48750  # 24h high at time of writing


def build_call() -> str:
    """Assemble the two-sentence call from its committed parts."""
    sentence_one = (
        f"BTC pushes {DIRECTION} tomorrow toward ${TARGET_USD:,} as "
        f"{CATALYST}."
    )
    sentence_two = f"The call is dead on {INVALIDATION}."
    return f"{sentence_one} {sentence_two}"


def main() -> None:
    call = build_call()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 400 characters.
    assert 1 <= len(call) <= 400, f"call is {len(call)} chars, must be 1-400"
    assert call.strip(), "call must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(call + "\n")


if __name__ == "__main__":
    main()
