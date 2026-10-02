#!/usr/bin/env python3
"""Validated numerical modules; never guesses the observation design."""
import math,statistics,importlib.metadata
import numpy as np
from scipy import stats
from io_utils import run,number

def analyze(d):
    mode=d['mode'];policy=d['missing_policy'];design=d['design']
    if policy not in ['reject','omit']:raise ValueError('missing_policy must be reject or omit')
    if design not in ['independent','paired']:raise ValueError('clustered/repeated designs need an appropriate model, not this module')
    excluded=0
    def vector(xs):
        nonlocal excluded
        if not isinstance(xs,list):raise ValueError('arrays required')
        missing=sum(x is None for x in xs)
        if missing and policy=='reject':raise ValueError('missing values rejected')
        excluded+=missing
        vals=np.array([number(x) for x in xs if x is not None])
        if len(vals)<2:raise ValueError('at least two observed values required')
        return vals
    def paired(a,b):
        nonlocal excluded
        if len(a)!=len(b):raise ValueError('paired vectors need identical lengths')
        if policy=='reject' and any(x is None or y is None for x,y in zip(a,b)):raise ValueError('missing pairs rejected')
        rows=[(number(x),number(y)) for x,y in zip(a,b) if x is not None and y is not None]
        excluded+=len(a)-len(rows)
        if len(rows)<3:raise ValueError('at least three complete pairs required')
        return np.array(rows).T
    def desc(x):
        sem=stats.sem(x);ci=stats.t.interval(.95,len(x)-1,loc=float(np.mean(x)),scale=float(sem)) if sem else (float(x[0]),float(x[0]))
        return {'n':len(x),'mean':float(np.mean(x)),'sd':float(np.std(x,ddof=1)),'median':float(np.median(x)),'mean_ci95':list(map(float,ci))}
    out={'mode':mode,'design':design,'missing_policy':policy,'limitations':['推論受設計、抽樣與假設限制；不顯著不證明等同；不自動推因果。'],'tools':{x:importlib.metadata.version(x) for x in ['numpy','scipy']}}
    if mode=='descriptive':
        x=vector(d['values']);out.update(desc(x))
        if len(x)>=3 and np.ptp(x)>0:
            test=stats.shapiro(x);out['shapiro']={'W':float(test.statistic),'p':float(test.pvalue),'interpretation':'p>.05 僅未拒絕偏離常態，不證明常態。'}
            if len(x)>5000:out['limitations'].append('Shapiro 大樣本 p 值精度有限。')
    elif mode in ['welch','paired']:
        if (mode=='paired')!=(design=='paired'):raise ValueError('mode and design disagree')
        if mode=='paired':a,b=paired(d['a'],d['b']);delta=a-b;se=stats.sem(delta);r=stats.ttest_rel(a,b);effect=float(np.mean(delta)/np.std(delta,ddof=1)) if np.std(delta,ddof=1)>0 else None;label='dz'
        else:
            a=vector(d['a']);b=vector(d['b']);r=stats.ttest_ind(a,b,equal_var=False);se=math.sqrt(np.var(a,ddof=1)/len(a)+np.var(b,ddof=1)/len(b));pooled=math.sqrt(((len(a)-1)*np.var(a,ddof=1)+(len(b)-1)*np.var(b,ddof=1))/(len(a)+len(b)-2));effect=float((np.mean(a)-np.mean(b))/pooled) if pooled else None;label='cohen_d_pooled'
        if se<=0:raise ValueError('zero standard error; inferential result undefined')
        ci=r.confidence_interval();out.update(a=desc(a),b=desc(b),mean_difference=float(np.mean(a)-np.mean(b)),t=float(r.statistic),df=float(r.df),p=float(r.pvalue),difference_ci95=[float(ci.low),float(ci.high)],effect_size={'type':label,'value':effect})
    elif mode=='anova':
        if design!='independent':raise ValueError('ANOVA module needs independent groups')
        groups=[vector(x) for x in d['groups']]
        if len(groups)<2:raise ValueError('two or more groups required')
        r=stats.f_oneway(*groups);allx=np.concatenate(groups);grand=np.mean(allx);ssb=sum(len(x)*(np.mean(x)-grand)**2 for x in groups);sst=np.sum((allx-grand)**2)
        if sst<=0:raise ValueError('constant data: ANOVA undefined')
        out.update(F=float(r.statistic),p=float(r.pvalue),df_between=len(groups)-1,df_within=len(allx)-len(groups),eta_squared=float(ssb/sst),groups=[desc(x) for x in groups]);out['limitations'].append('此單因子 ANOVA 假設等變異，未以自動檢定證明。')
    elif mode=='pearson':
        if design!='paired':raise ValueError('Pearson input must use paired rows')
        a,b=paired(d['a'],d['b'])
        if np.ptp(a)==0 or np.ptp(b)==0:raise ValueError('constant variable: correlation undefined')
        r=stats.pearsonr(a,b);ci=r.confidence_interval();out.update(n=len(a),r=float(r.statistic),p=float(r.pvalue),ci95=[float(ci.low),float(ci.high)])
    elif mode=='ols':
        if design!='independent':raise ValueError('OLS module requires independent errors; clustered data need another model')
        import statsmodels.api as sm
        ys=d['y'];xs=d['x']
        if len(ys)!=len(xs) or not xs:raise ValueError('x/y row lengths differ')
        widths={len(x) for x in xs}
        if len(widths)!=1 or next(iter(widths))<1:raise ValueError('predictor rows must have common nonzero width')
        rows=[]
        for y,x in zip(ys,xs):
            if y is None or any(v is None for v in x):
                if policy=='reject':raise ValueError('missing row rejected')
                excluded+=1;continue
            rows.append((number(y),[number(v) for v in x]))
        if len(rows)<=next(iter(widths))+1:raise ValueError('insufficient residual degrees of freedom')
        y=np.array([r[0] for r in rows]);X=sm.add_constant(np.array([r[1] for r in rows]),has_constant='add')
        if np.linalg.matrix_rank(X)<X.shape[1]:raise ValueError('rank-deficient predictors')
        fit=sm.OLS(y,X).fit();out.update(n=len(y),coefficients=fit.params.tolist(),ci95=fit.conf_int().tolist(),p=fit.pvalues.tolist(),r_squared=float(fit.rsquared),residuals=fit.resid.tolist());out['tools']['statsmodels']=importlib.metadata.version('statsmodels')
    elif mode=='chi_square':
        if design!='independent':raise ValueError('independent counts required')
        t=np.array([[number(x) for x in row] for row in d['table']])
        if t.ndim!=2 or min(t.shape)<2 or np.any(t<0) or np.any(t!=np.floor(t)):raise ValueError('at least 2x2 nonnegative integer counts required')
        if np.any(t.sum(axis=0)==0) or np.any(t.sum(axis=1)==0):raise ValueError('zero row/column margin')
        r=stats.chi2_contingency(t,correction=False);out.update(chi2=float(r.statistic),p=float(r.pvalue),df=int(r.dof),expected=r.expected_freq.tolist(),n=int(t.sum()),cramers_v=float(math.sqrt(r.statistic/(t.sum()*min(t.shape[0]-1,t.shape[1]-1)))))
        if np.any(r.expected_freq<5):out['limitations'].append('有期望次數小於5，漸近 p 值可能不適合；評估精確或模擬方法。')
    else:raise ValueError('unsupported mode')
    out['excluded_rows_or_values']=excluded
    # IO rejects nonfinite computations rather than publishing NaN as a result.
    return out
if __name__=='__main__':run(analyze)
