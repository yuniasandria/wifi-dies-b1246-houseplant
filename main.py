import os

ENTRY = (
    "When Wi-Fi dies, I promote the houseplant to IT support, give it "
    "20 minutes and a sticky note, then escalate to my grandma, who "
    "fixes everything by unplugging it and judging it."
)


def main():
    assert 1 <= len(ENTRY) <= 240
    assert "\n" not in ENTRY and ENTRY.endswith(".")
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
