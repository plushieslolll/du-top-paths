#!/usr/bin/env python3
"""Rank disk usage by KiB from Linux du output"""
import heapq
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 du-top-paths.py COUNT")
    print(__doc__)
    print('Pipe tab-separated du -sk -- */ into this command. Pass the number of paths to keep. Only the largest entries are retained. Newlines in names are unsupported.')
    print('Example: python3 du-top-paths.py 2 < example.txt')
    sys.exit(0)

limit = int(sys.argv[1])
if limit < 1:
    sys.exit('Choose a positive result count')
def rows():
    for line in sys.stdin:
        size, sep, path = line.rstrip('\n').partition('\t')
        if sep and size.isdigit():
            yield int(size),path
for size,path in heapq.nlargest(limit,rows()):
    print(f'{size/1024:.2f} MiB  {path}')
