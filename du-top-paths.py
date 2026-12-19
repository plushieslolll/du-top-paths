#!/usr/bin/env python3
"""Rank disk usage by KiB from Linux du output"""
import heapq
import sys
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
