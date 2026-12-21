#!/usr/bin/env python3
"""Rank disk usage by KiB from Linux du output"""
import json
import heapq
import sys

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 du-top-paths.py [--jsonl] [-0 | --null] COUNT")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Pipe tab-separated du -sk -- */ into this command. Pass the number of paths to keep. Only the largest entries are retained. Use -0 with du -0 for NUL-delimited input and output.')
    print('Example: python3 du-top-paths.py 2 < example.txt')
    sys.exit(0)

zero = sys.argv[1:2] in (['-0'], ['--null'])
args = sys.argv[2:] if zero else sys.argv[1:]
if len(args) != 1 or not args[0].isdecimal():
    sys.exit('Expected a positive count, optionally preceded by -0')
limit = int(args[0])
if limit < 1:
    sys.exit('Choose a positive result count')
def records():
    if not zero:
        for line in sys.stdin:
            yield line.removesuffix('\n')
        return
    pending = ''
    while chunk := sys.stdin.read(65536):
        *complete, pending = (pending + chunk).split('\0')
        yield from complete
    if pending:
        sys.exit('Missing final NUL delimiter')


def rows():
    for line in records():
        size, sep, path = line.partition('\t')
        if sep and size.isdigit():
            yield int(size),path
for size,path in heapq.nlargest(limit,rows()):
    if jsonl:
        print(json.dumps({
            'path': path,
            'size_kib': size,
        }, allow_nan=False))
    else:
        print(f'{size/1024:.2f} MiB  {path}', end='\0' if zero else '\n')
