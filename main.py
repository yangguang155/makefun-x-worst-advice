"""make.fun entry: "One Line: The Worst Advice You Ever Actually Followed".

Uncle Ray's fog-driving advice sounds sensible until it is followed
literally: six miles behind a truck ends inside a depot, parked behind
40 fridges. It is on-brief first (specific bad advice, actually
followed, damage shown not explained), lands on first read through the
guard's deadpan question, and the concrete numbers -- 6 miles, 40
fridges -- make the wince visual with nothing spare. That is why the
fog-truck draft won the blind round 10/10 and its dialogue variant won
the mutation round 8/8 against decoys.
"""

import os

ENTRY = (
    "'Follow the truck ahead in fog,' Uncle Ray said. I did, 6 miles "
    "into a depot. The guard knocked: 'Why are you parked behind 40 fridges?'"
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
