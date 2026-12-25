"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message from an empty desk coffee mug to its
owner, begging for a refill, into entry.txt under MAKEFUN_OUTPUT_DIR
(falling back to /output), and prints the same line.
"""

import os

TEXT = "u up? it's ur mug — i've babysat ur cold 9am coffee for six hours, my handle is filing for divorce, refill me or i tell the kettle everything."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
