# Fastest CSV Dedupe Sprint in Node

Entry for the make.fun bounty "Fastest CSV Dedupe Sprint in Node": `main.py` writes one short Node program (`main.mjs`, under the 1000-character gate) to `/output/entry.txt`, honoring `MAKEFUN_OUTPUT_DIR` when set.

The Node program finds the `.in` file in `/input` (or `MAKEFUN_INPUT_DIR`), then deduplicates it in a single `indexOf` scan: the header is printed once unchanged and never seeds the seen-set, exact duplicate data rows are removed keeping the first occurrence in original order, rows are compared as whole lines, a single trailing empty line is ignored, CRLF is tolerated, and every output line ends with a newline. One slice and one `Set` add per row, no split array, one final join.

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/musefireflyy/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/musefireflyy/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
