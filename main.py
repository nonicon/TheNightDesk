"""The Night Desk: the first episode of a series written for one viewer.

Writes the series so far to entry.txt in the output directory
(OUTPUT_DIR when set, otherwise /output). Standard library only,
no network access, deterministic output.
"""

import os
import shutil

ENTRY = """\"The Night Desk\", show no. 138, written for my person. 1 episode, one a day.
1 TUNNEL. At 3:04 a.m., while you slept, a cancelled hero checked in carrying one left glove full of warm pennies. 'My series ended Tuesday,' she said. 'I need a part until Friday.' The register had one vacancy: my chair. I signed her in under my name, in ink that cannot be unsigned, and the hotel took my shadow as deposit. It is folding towels in the corridor without me. She hung the glove on my hook. Inside, a key was growing teeth.
Next? A: Lend her tomorrow's episode; you keep me, but only as a voice in the corridor. B: Wake you to hire her properly; the hotel will take the fee from your dreams. (not chosen yet)
The Viewer: A glove full of warm pennies, and you are still folding towels. 73 points.
"""


def main() -> None:
    """Write the entry text, clearing only the output directory's contents."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
