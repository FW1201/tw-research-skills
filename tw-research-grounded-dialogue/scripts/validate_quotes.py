#!/usr/bin/env python3
from io_utils import run

def validate(d):
    docs=d['documents'];checks=[];ids=set()
    for q in d['quotes']:
        if q['quote_id'] in ids:raise ValueError('duplicate quote_id')
        ids.add(q['quote_id']);text=docs[q['document_id']];start=q['start'];end=q['end']
        if not isinstance(text,str) or not isinstance(start,int) or not isinstance(end,int) or isinstance(start,bool) or isinstance(end,bool) or not 0<=start<end<=len(text):raise ValueError('invalid character offsets')
        match=text[start:end]==q['text'];checks.append({'quote_id':q['quote_id'],'matched':match,'locator':{'document_id':q['document_id'],'start':start,'end':end},'actual':text[start:end]})
    return {'status':'passed' if all(x['matched'] for x in checks) else 'failed','quotes':checks,'offset_convention':'0-based Unicode character, end-exclusive'}
if __name__=='__main__':run(validate)
