import os

ENTRY = """// First record per id wins; ids sort numerically (negatives included).
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
const sorted = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);
process.stdout.write(JSON.stringify(sorted));
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
