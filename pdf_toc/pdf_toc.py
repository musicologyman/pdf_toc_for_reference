#!/usr/bin/env -S uv run --script
#
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "icecream",
#     "pymupdf",
# ]
# ///

import argparse
import csv
from pathlib import Path
import sys

from icecream import ic
import pymupdf

def format_chapter_name(chapter, name, page):
    return chapter + " " + name


def parse_toc(toc_file: Path|str, page_offset: int):
    with open(toc_file, newline='') as fp:
        rows = [row for row in csv.reader(fp)]
    for row in rows:
        row[0] = int(row[0])
        row[2] = int(row[2]) + page_offset
    return rows


def main():

    parser = argparse.ArgumentParser(
        description='Adds "table of contents" to pdf files.')

    parser.add_argument("--offset", type=int, default=0,
                        help="site offset when the first chapter starts.")

    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    input_file: Path = args.input

    toc_file: Path = input_file.with_suffix('.csv')
    output_file: Path = input_file.with_stem(f'{input_file.stem}_with_toc')

    toc = parse_toc(toc_file, args.offset)
    ic(toc)

    # write toc
    doc = pymupdf.open(input_file)
    doc.set_toc(toc, collapse=0)
    doc.save(output_file)

    # done


if __name__ == "__main__":
    main()
