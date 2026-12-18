"""Write the entry text: a Node.js 22 program that cleans up a JSON array.

The embedded program reads a JSON array of records from stdin, keeps the
first record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
ENTRY_OUTPUT overrides the output path (default /output/entry.txt).
"""

import os

ENTRY = """\
// JSON cleanup: keep the first record per id, sort by id, print JSON.
// Records pass through untouched, so every field is preserved as read.
const fs = require('node:fs');

const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// First record wins: a later duplicate id never replaces the stored one.
// A Map gives O(1) lookup per record, so the whole pass is O(n).
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Ids are unique now. Compare as numbers, not strings, so negatives
// order correctly (-10 before -2 before 0); direct comparison also
// stays exact at the largest safe integers, where subtraction rounds.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id < b.id ? -1 : 1)
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
