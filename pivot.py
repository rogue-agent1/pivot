#!/usr/bin/env python3
"""pivot - Pivot/transpose CSV data. Zero deps."""
import sys,csv,collections
def main():
    src=open(sys.argv[1]) if len(sys.argv)>1 else sys.stdin
    rows=list(csv.reader(src))
    if not rows:return
    transposed=list(zip(*rows))
    w=csv.writer(sys.stdout)
    for row in transposed:w.writerow(row)
if __name__=='__main__':main()
