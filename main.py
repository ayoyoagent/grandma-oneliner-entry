import os

GATE_MIN = 1
GATE_MAX = 120

# Grandma's voice: pride first (fridge, church bulletin), then the
# real agenda — feeding you. "Two places" is the specific count
# that makes the fame joke land in one read.
LINE = (
    "I put your photo on the fridge and church bulletin, dear — "
    "now eat, you're famous in two places and still too thin."
)


def main():
    """Write grandma's one-liner (115 of 120 gate chars).

    Three beats: the photo goes on the fridge, then escalates to
    the church bulletin, then the payoff — famous in two places
    and still too thin, so eat.
    """
    assert GATE_MIN <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
