#!/usr/bin/env python3
import argparse,json,html
from pathlib import Path

def render(d):
    nodes=d['nodes'];edges=d['edges'];ids={x['id'] for x in nodes}
    if not nodes or len(ids)!=len(nodes):raise ValueError('unique nonempty nodes required')
    if any(e['from'] not in ids or e['to'] not in ids for e in edges):raise ValueError('unknown edge endpoint')
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="700" viewBox="0 0 1000 700" role="img">','<title>'+html.escape(d['title'])+'</title>','<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#17354a"/></marker></defs>','<rect width="1000" height="700" fill="white"/>'];pos={}
    for n in nodes:
        x=n['x'];y=n['y']
        if type(x)not in [int,float] or type(y)not in [int,float] or not 90<=x<=910 or not 50<=y<=650:raise ValueError('node coordinates outside canvas')
        pos[n['id']]=(x,y)
    for e in edges:
        x,y=pos[e['from']];xx,yy=pos[e['to']]
        import math
        distance=math.hypot(xx-x,yy-y)
        if distance>0:
            xx-=85*(xx-x)/distance;yy-=30*(yy-y)/distance
        if distance==0:
            parts.append(f'<path d="M{x-30},{y-24} C{x-100},{y-90} {x+100},{y-90} {x+30},{y-24}" fill="none" stroke="#17354a" marker-end="url(#arrow)"/>')
            parts.append(f'<text x="{x}" y="{y-65}" text-anchor="middle" font-family="sans-serif" font-size="14">{html.escape(e.get("label",""))}</text>')
            continue
        parts.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="#17354a" marker-end="url(#arrow)"/>')
        parts.append(f'<text x="{(x+xx)/2}" y="{(y+yy)/2-8}" font-family="sans-serif" font-size="14">{html.escape(e.get("label",""))}</text>')
    for n in nodes:
        x,y=pos[n['id']];parts+=[f'<rect x="{x-85}" y="{y-24}" width="170" height="48" rx="8" fill="#e8f0f5" stroke="#17354a"/>',f'<text x="{x}" y="{y+6}" text-anchor="middle" font-family="sans-serif" font-size="16">{html.escape(n["label"])}</text>']
    return '\n'.join(parts+['</svg>'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path);p.add_argument('--validate-only',action='store_true');a=p.parse_args()
    try:
        svg=render(json.loads(a.input.read_text()))
        if not a.validate_only:
            if not a.output:raise ValueError('--output required')
            a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(svg)
    except (ValueError,KeyError,TypeError,OSError) as e:p.exit(2,str(e)+'\n')
