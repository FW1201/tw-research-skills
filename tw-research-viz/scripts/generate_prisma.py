#!/usr/bin/env python3
"""Content-driven PRISMA counts, reports/studies distinction, SVG/PNG."""
import argparse,json,hashlib,html
from pathlib import Path
FIELDS=['identified','duplicates','removed_other','screened','screened_excluded','reports_sought','reports_not_retrieved','reports_assessed','included_reports']
EXAMPLE={'identified':12,'duplicates':2,'removed_other':0,'screened':10,'screened_excluded':4,'reports_sought':6,'reports_not_retrieved':1,'reports_assessed':5,'exclusion_reasons':{'不符對象':2},'included_reports':3,'report_study_ids':['S1','S1','S2']}

def validate(d):
    for k in FIELDS:
        if type(d[k]) is not int or d[k]<0:raise ValueError(k+' must be a nonnegative integer')
    reasons=d['exclusion_reasons']
    if not isinstance(reasons,dict) or any(not k.strip() or type(v)is not int or v<0 for k,v in reasons.items()):raise ValueError('invalid exclusion_reasons')
    checks=[(d['identified'],d['duplicates']+d['removed_other']+d['screened']),(d['screened'],d['screened_excluded']+d['reports_sought']),(d['reports_sought'],d['reports_not_retrieved']+d['reports_assessed']),(d['reports_assessed'],sum(reasons.values())+d['included_reports'])]
    if any(a!=b for a,b in checks):raise ValueError('PRISMA counts do not conserve records/reports')
    ids=d['report_study_ids']
    if len(ids)!=d['included_reports'] or any(not isinstance(x,str) or not x.strip() for x in ids):raise ValueError('one study ID per included report required')
    return len(set(ids))

def labels(d):
    studies=validate(d)
    return [f"識別紀錄 records：{d['identified']}｜移除重複：{d['duplicates']}｜其他移除：{d['removed_other']}",f"篩選紀錄：{d['screened']}｜排除紀錄：{d['screened_excluded']}",f"尋求報告 reports：{d['reports_sought']}｜未取得全文：{d['reports_not_retrieved']}",f"全文報告審查：{d['reports_assessed']}｜排除：{sum(d['exclusion_reasons'].values())}",f"納入報告：{d['included_reports']}｜獨立研究 studies：{studies}"]

def render(d,output,example=False):
    ls=labels(d);output=Path(output);output.parent.mkdir(parents=True,exist_ok=True)
    title='PRISMA 2020 數量摘要'+('（範例）' if example else '')
    if output.suffix.lower()=='.png':
        import matplotlib;matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from matplotlib import font_manager
        fonts={f.name for f in font_manager.fontManager.ttflist}
        candidates=['Noto Sans CJK TC','Noto Sans CJK JP','Arial Unicode MS','PingFang TC','Heiti TC']
        selected=next((x for x in candidates if x in fonts),None)
        if selected is None:raise ValueError('Chinese font unavailable; export SVG instead')
        plt.rcParams['font.family']=[selected];fig,ax=plt.subplots(figsize=(10,8));ax.axis('off');ax.set_xlim(0,1);ax.set_ylim(0,1)
        ax.text(.5,.96,title,ha='center')
        for i,label in enumerate(ls):
            y=.82-i*.15;ax.text(.5,y,label,ha='center',bbox={'facecolor':'#e8f0f5','pad':12})
            if i<4:ax.annotate('',xy=(.5,y-.10),xytext=(.5,y-.035),arrowprops={'arrowstyle':'->'})
        fig.savefig(output,dpi=300,bbox_inches='tight');plt.close(fig)
    elif output.suffix.lower()=='.svg':
        parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="650" viewBox="0 0 1000 650" role="img">','<title>'+html.escape(title)+'</title>','<rect width="1000" height="650" fill="white"/>','<g font-family="sans-serif" font-size="20" fill="#17354a">',f'<text x="500" y="35" text-anchor="middle">{html.escape(title)}</text>']
        for i,label in enumerate(ls):
            y=65+i*95;parts+= [f'<rect x="40" y="{y}" width="920" height="60" rx="8" fill="#e8f0f5" stroke="#17354a"/>',f'<text x="500" y="{y+38}" text-anchor="middle">{html.escape(label)}</text>']
            if i<4:parts.append(f'<text x="500" y="{y+84}" text-anchor="middle">↓</text>')
        parts+=['<text x="40" y="580" font-size="16">排除理由：'+html.escape('；'.join(f'{k} {v}' for k,v in d['exclusion_reasons'].items()))+'</text>','<text x="40" y="615" font-size="14">數量圖不代表完成檢索、全文審查或證據品質評估。</text>','</g></svg>'];output.write_text('\n'.join(parts))
    else:raise ValueError('output must be SVG or PNG')
    return {'schema_version':'1.0','counts':d,'included_studies':len(set(d['report_study_ids'])),'example':example,'checks_run':['nonnegative','records/reports conservation','report/study mapping'],'limitations':['本版是資料庫路線數量摘要；其他搜尋來源、更新型回顧須使用適用完整圖版。']}

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path);p.add_argument('--output',type=Path);p.add_argument('--example',action='store_true');p.add_argument('--validate-only',action='store_true')
    # Legacy numbers remain explicit, never default to an invented study.
    for k in ['identified','duplicates','screened_excl','fulltext_excl','included']:p.add_argument('--'+k,type=int)
    a=p.parse_args()
    try:
        legacy=[a.identified,a.duplicates,a.screened_excl,a.fulltext_excl,a.included]
        if sum([bool(a.input),a.example,any(x is not None for x in legacy)])!=1:raise ValueError('choose --input, --example, or all explicit legacy counts')
        if a.input:d=json.loads(a.input.read_text())
        elif a.example:d=EXAMPLE
        else:
            if any(x is None for x in legacy):raise ValueError('all legacy counts required; migrate to --input for report/study mapping')
            d={'identified':a.identified,'duplicates':a.duplicates,'removed_other':0,'screened':a.identified-a.duplicates,'screened_excluded':a.screened_excl,'reports_sought':a.identified-a.duplicates-a.screened_excl,'reports_not_retrieved':0,'reports_assessed':a.identified-a.duplicates-a.screened_excl,'exclusion_reasons':{'舊介面未分類排除':a.fulltext_excl},'included_reports':a.included,'report_study_ids':[f'legacy-{i}' for i in range(a.included)]}
        validate(d)
        if a.validate_only:print('PASS counts');return
        if not a.output:raise ValueError('--output required')
        result=render(d,a.output,a.example);result['input_sha256']=hashlib.sha256(a.input.read_bytes()).hexdigest() if a.input else None
        a.output.with_suffix(a.output.suffix+'.validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(a.output)
    except (ValueError,KeyError,TypeError,OSError,ImportError) as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
