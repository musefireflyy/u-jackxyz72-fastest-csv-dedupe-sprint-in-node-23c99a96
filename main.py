import os
from pathlib import Path

ENTRY = """// main.mjs — one-pass dedupe: header once, first occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const e = process.env, inDir = e.MAKEFUN_INPUT_DIR || '/input';
const outDir = e.MAKEFUN_OUTPUT_DIR || '/output';
const name = readdirSync(inDir).find(f => f.endsWith('.in'));
const text = readFileSync(`${inDir}/${name}`, 'utf8');
const seen = new Set(), out = [];
let start = 0, header = true;
// One slice + one Set add per row; ending at text.length drops the
// single trailing empty line.
while (start < text.length) {
  let end = text.indexOf('\\n', start);
  if (end < 0) end = text.length;
  let row = text.slice(start, end);
  if (row.endsWith('\\r')) row = row.slice(0, -1);
  if (header) { out.push(row); header = false; } // header not seeded
  else if (seen.size < seen.add(row).size) out.push(row);
  start = end + 1;
}
writeFileSync(`${outDir}/${name.replace(/\\.in$/, '.out')}`,
  out.length ? out.join('\\n') + '\\n' : '');
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1000-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
