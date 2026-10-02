import importlib.util,json,subprocess,sys
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[1]
def module(skill,file):
 p=ROOT/('tw-research-'+skill)/'scripts';sys.path.insert(0,str(p));spec=importlib.util.spec_from_file_location(skill.replace('-','_')+'_'+file,p/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def test_descriptive_reference():
 r=module('stat-consultant','analyze.py').analyze({'mode':'descriptive','design':'independent','missing_policy':'omit','values':[1,2,None,3]})
 assert r['mean']==2 and r['sd']==1 and r['excluded_rows_or_values']==1 and r['n']==3
 assert r['mean_ci95'][0]==pytest.approx(-.4841377117)

def test_welch_reference():
 r=module('stat-consultant','analyze.py').analyze({'mode':'welch','design':'independent','missing_policy':'reject','a':[1,2,3,4],'b':[2,3,4,5]})
 assert r['mean_difference']==-1 and r['t']==pytest.approx(-1.095445115) and r['df']==pytest.approx(6)
 assert r['difference_ci95'][0]<-1<r['difference_ci95'][1]

def test_paired_listwise_and_reference():
 r=module('stat-consultant','analyze.py').analyze({'mode':'paired','design':'paired','missing_policy':'omit','a':[1,3,None,6],'b':[0,1,100,3]})
 assert r['a']['n']==3 and r['excluded_rows_or_values']==1 and r['mean_difference']==2 and r['t']==pytest.approx(3.464101615)

def test_anova_reference():
 r=module('stat-consultant','analyze.py').analyze({'mode':'anova','design':'independent','missing_policy':'reject','groups':[[1,2,3],[4,5,6]]})
 assert r['F']==pytest.approx(13.5) and r['eta_squared']==pytest.approx(27/35)

def test_ols_reference():
 r=module('stat-consultant','analyze.py').analyze({'mode':'ols','design':'independent','missing_policy':'reject','x':[[0],[1],[2],[3],[4]],'y':[1.1,2.9,5.2,6.8,9.0]})
 assert r['coefficients']==pytest.approx([1.06,1.97]) and len(r['ci95'])==2

def test_chi_square_and_correlation():
 f=module('stat-consultant','analyze.py').analyze
 r=f({'mode':'chi_square','design':'independent','missing_policy':'reject','table':[[10,20],[20,10]]});assert r['chi2']==pytest.approx(20/3)
 r=f({'mode':'pearson','design':'paired','missing_policy':'reject','a':[1,2,3,4],'b':[2,4,6,8]});assert r['r']==pytest.approx(1)

@pytest.mark.parametrize('d',[{'mode':'descriptive','design':'independent','missing_policy':'reject','values':[1,None,3]},{'mode':'paired','design':'independent','missing_policy':'reject','a':[1,2,3],'b':[1,2,3]},{'mode':'welch','design':'clustered','missing_policy':'reject','a':[1,2,3],'b':[2,3,4]},{'mode':'descriptive','design':'independent','missing_policy':'reject','values':[1,float('inf')]}])
def test_invalid_analysis(d):
 with pytest.raises(ValueError):module('stat-consultant','analyze.py').analyze(d)

def test_power_known_benchmark_and_attrition():
 r=module('experiment-planner','power.py').calculate({'design':'independent','effect_size':.5,'effect_basis':'sensitivity assumption','alpha':.05,'power':.8,'attrition':.1})
 assert r['completed_sample']=={'group1':64,'group2':64,'total':128} and r['recruitment']=={'group1':72,'group2':72,'total':144}
 with pytest.raises(ValueError):module('experiment-planner','power.py').calculate({'design':'cluster','effect_size':.5,'effect_basis':'assumption','alpha':.05,'power':.8})

def test_randomization_reproducible_balanced():
 f=module('experiment-planner','randomize.py').assign;d={'ids':['s'+str(i) for i in range(11)],'seed':42,'groups':['A','B']};a=f(d);assert a==f(d) and len({r['id'] for r in a['assignments']})==11
 assert sum(r['group']=='A' for r in a['assignments'])==6

def test_kappa_and_undefined():
 f=module('content-analysis','reliability.py').calculate;assert f({'ratings':[['A','A'],['A','B'],['B','B'],['B','A']]})['cohens_kappa']==0
 assert f({'ratings':[['A','A'],['A','A']]})['status']=='undefined'

def test_quote_offsets_detect_mutation():
 f=module('qualitative-analyzer','validate_quotes.py').validate;d={'documents':{'D1':'甲乙丙丁'},'quotes':[{'quote_id':'Q','document_id':'D1','start':1,'end':3,'text':'乙丙'}]};assert f(d)['status']=='passed';d['quotes'][0]['text']='乙丁';assert f(d)['status']=='failed'

def test_metadata_not_existence_proof():
 r=module('citation-checker','check_metadata.py').compare({'citation':{'title':'研究A','year':2024},'metadata':{'title':'研究B','year':2024}});assert r['differences'][0]['field']=='title' and r['existence_status']=='requires_source_readback'

def test_prisma_conservation_report_studies():
 f=module('viz','generate_prisma.py');d=dict(f.EXAMPLE);assert f.validate(d)==2
 d['reports_not_retrieved']=2
 with pytest.raises(ValueError):f.validate(d)
 d=dict(f.EXAMPLE);d['identified']=-1
 with pytest.raises(ValueError):f.validate(d)

def test_prisma_cli_no_silent_example(tmp_path):
 script=ROOT/'tw-research-viz/scripts/generate_prisma.py';out=tmp_path/'x.svg';r=subprocess.run([sys.executable,str(script),'--output',str(out)],capture_output=True);assert r.returncode==2 and not out.exists()
 r=subprocess.run([sys.executable,str(script),'--example','--output',str(out)],cwd=tmp_path,capture_output=True);assert r.returncode==0 and '（範例）' in out.read_text()

def test_framework_reference_and_escaping():
 f=module('viz','generate_framework.py').render;d={'title':'A&B','nodes':[{'id':'a','label':'<甲>','x':200,'y':200},{'id':'b','label':'乙','x':600,'y':400}],'edges':[{'from':'a','to':'b','label':'影響'}]};text=f(d);assert '&lt;甲&gt;' in text and 'marker-end' in text
 d['edges'][0]['to']='missing'
 with pytest.raises(ValueError):f(d)
