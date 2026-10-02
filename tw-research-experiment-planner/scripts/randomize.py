#!/usr/bin/env python3
import random
from io_utils import run

def assign(d):
    ids=d['ids'];seed=d['seed'];groups=d['groups']
    if not isinstance(seed,int) or isinstance(seed,bool):raise ValueError('integer seed required')
    if len(ids)!=len(set(ids)) or len(groups)!=len(set(groups)) or len(groups)<2 or len(ids)<len(groups):raise ValueError('unique ids and at least two unique groups required')
    shuffled=ids.copy();random.Random(seed).shuffle(shuffled)
    return {'seed':seed,'assignments':[{'id':x,'group':groups[i%len(groups)]} for i,x in enumerate(shuffled)],'limitations':['簡單平衡個人分派；分層、群聚及配對設計需另訂程序。']}
if __name__=='__main__':run(assign)
