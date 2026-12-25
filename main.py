import os

ENTRY = (
    "I'm spending my last 1% on this, not your maps—congratulations, "
    "you're navigating home by vibes and poor decisions."
)


def main():
    # One line, one sentence, safely under the strictest text gate (120).
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
