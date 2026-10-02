#!/usr/bin/env python3
import re,unicodedata
from io_utils import run

def norm(x):return re.sub(r'\s+',' ',unicodedata.normalize('NFKC',str(x)).casefold()).strip()
def compare(d):
    provided=d['citation'];retrieved=d['metadata'];evidence=d.get('evidence_url');fields=['title','authors','year','container','doi'];diff=[];unknown=[]
    for k in fields:
        if k not in provided or k not in retrieved:unknown.append(k);continue
        a,b=provided[k],retrieved[k]
        if k=='authors':same=[norm(x) for x in a]==[norm(x) for x in b]
        elif k=='doi':same=norm(a).removeprefix('https://doi.org/')==norm(b).removeprefix('https://doi.org/')
        else:same=norm(a)==norm(b)
        if not same:diff.append({'field':k,'provided':a,'retrieved':b})
    return {'comparison':'differences' if diff else 'matching_available_fields','differences':diff,'unknown_fields':unknown,'evidence_url':evidence,'existence_status':'requires_source_readback','limitations':['比對不執行網路查詢，也不證明來源真實或支持主張。']}
if __name__=='__main__':run(compare)
