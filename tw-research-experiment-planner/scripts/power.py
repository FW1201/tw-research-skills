#!/usr/bin/env python3
import math,importlib.metadata
from statsmodels.stats.power import TTestIndPower,TTestPower
from io_utils import run,number

def calculate(d):
    design=d['design'];effect=number(d['effect_size']);alpha=number(d['alpha']);power=number(d['power']);loss=number(d.get('attrition',0));alternative=d.get('alternative','two-sided')
    if effect<=0 or not 0<alpha<1 or not 0<power<1 or not 0<=loss<1:raise ValueError('invalid effect, alpha, power or attrition')
    if alternative not in ['two-sided','larger']:raise ValueError('alternative must be two-sided or larger; directional effect is positive')
    if not d.get('effect_basis'):raise ValueError('effect_basis required: study estimate or sensitivity assumption')
    if design=='independent':
        ratio=number(d.get('ratio',1))
        if ratio<=0:raise ValueError('ratio must be positive')
        n=float(TTestIndPower().solve_power(effect_size=effect,alpha=alpha,power=power,ratio=ratio,alternative=alternative));n1=math.ceil(n);n2=math.ceil(n*ratio)
        completed={'group1':n1,'group2':n2,'total':n1+n2};recruit={'group1':math.ceil(n1/(1-loss)),'group2':math.ceil(n2/(1-loss))};recruit['total']=sum(recruit.values())
    elif design=='paired':
        n=math.ceil(float(TTestPower().solve_power(effect_size=effect,alpha=alpha,power=power,alternative=alternative)));completed={'complete_pairs':n};recruit={'participants':math.ceil(n/(1-loss))}
    else:raise ValueError('only independent and paired t designs implemented; cluster design needs ICC/appropriate model')
    return {'design':design,'assumptions':d,'completed_sample':completed,'recruitment':recruit,'statsmodels_version':importlib.metadata.version('statsmodels'),'limitations':['計算依效果量與模型假設，不保證實際 power；配對效果量為差值標準化。']}
if __name__=='__main__':run(calculate)
