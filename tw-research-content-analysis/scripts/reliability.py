#!/usr/bin/env python3
from collections import Counter
from io_utils import run

def calculate(d):
    rows=d['ratings']
    if not rows or any(len(x)!=2 for x in rows):raise ValueError('ratings needs pairs from two independent coders')
    if any(x is None or y is None for x,y in rows):raise ValueError('missing ratings: decide treatment before computation')
    a=Counter(x for x,y in rows);b=Counter(y for x,y in rows);n=len(rows);po=sum(x==y for x,y in rows)/n;pe=sum(a[k]*b[k] for k in a.keys()|b.keys())/n**2
    return {'n':n,'observed_agreement':po,'chance_agreement':pe,'cohens_kappa':None if pe==1 else (po-pe)/(1-pe),'status':'undefined' if pe==1 else 'computed','limitations':['僅兩編碼者、完整配對名目單標籤；不適用反身性主題分析的品質判定。']}
if __name__=='__main__':run(calculate)
