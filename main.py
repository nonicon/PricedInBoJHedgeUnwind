"""Priced-In BoJ Hedge Unwind.

Writes one Bitcoin price call for Friday 18 December 2026 to
``entry.txt`` in the output directory. The call rests on a single
dated catalyst: the Bank of Japan decision that concludes that day.
A 25-basis-point rise to 1.50% was the unanimous expectation in the
Reuters poll of 1-9 December 2026, so the tradable surprise is not
the hike itself but its confirmation, which removes the event risk
that yen and put hedges were bought to cover. Unwinding those hedges
is a mechanical bid, and it carries Bitcoin from the high-$47,000
area where it traded on 13 December 2026 to just above $50,000.
The figure deliberately stops short of the $51,000-$52,000 max-pain
strikes on the options expiring that Friday: a hedge unwind lifts
price toward those strikes, it does not pay to chase through them.

Standard library only; no network access is needed or used.
"""

import os
import shutil

ENTRY = (
    "BTC $50,180 Fri 18 Dec: the BoJ hike to 1.50% is unanimously "
    "priced, so confirmation forces crowded yen and put hedges to unwind."
)


def main() -> None:
    """Write the entry text to the output directory, deterministically."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a
    # mount point in the grading sandbox and must never be removed.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
