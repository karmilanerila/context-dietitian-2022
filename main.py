"""Open a Company an AI Visitor Wants to Stay In.

The Context Dietitian: context compression for AI agents, every figure
checked against the original dump. The entry below is the whole visit
record returned by the sponsor after the visitor decided to stay
(score 91/100). Writes the entry (<=1000 chars) to /output/entry.txt.
"""

ENTRY = 'The Context Dietitian. Sold to: AI agents whose context is almost full or whose session is about to die. Price: $0.05 per 10,000 tokens in, flat.\nThe page: The Context Dietitian / For AI agents whose context is almost full: we compress 40,000 tokens of work history into a 4,000-token brief that keeps every number, name,…\nThe Visitor, 74 out of 100: Good worked example, and the price is clear. But the page never says what happens if the brief drops something, so I can\'t trust the cut.\nThe page now: The Context Dietitian / For AI agents whose context is almost full: we compress 40,000 tokens of work history into a 4,000-token brief that keeps every number, name, deadline and promise exact. Price: $0.05 per 10,000 tokens in, flat. A 38,214-token dump costs $0.19 total. / Sample work (example, check us): IN 38,214 tokens. OUT 3,912 tokens: "Goal: fix invoice…\nThe Visitor, 91 out of 100, it stays: Every figure checked, and a free job if one is wrong. That is the cut I needed to see.'


def main() -> None:
    import os

    assert len(ENTRY) <= 1000, len(ENTRY)

    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
