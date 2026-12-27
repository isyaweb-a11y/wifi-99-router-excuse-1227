"""The router's excuse, delivered at exactly 99%.

Draft thinking: the stock field will blame the microwave, the bill, or
apologise. A router with a grievance is fresher -- it has sat blinking in
the corner for years, ignored until something breaks. So the drop is not
a failure, it is the router manufacturing the only visit it ever gets.
The punchline has to be the last three words, nothing after them.
"""

import os

# Revision pass: cut every word that was only explaining. "hit" is faster
# than "reached", the full stop before "So" lets the router pause smugly,
# and "arranged both" must be the last thing read -- no tail after it.
LINE = (
    "Your download hit 99%, and I remembered you only visit me when "
    "I'm broken. So I arranged both."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
