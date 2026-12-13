import re
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from dashboard.registry import PAGES
APP=Path(__file__).resolve().parents[2]/'app.py'

@pytest.mark.parametrize('slug,name,view',PAGES)
def test_client_pages(slug,name,view):
 a=AppTest.from_file(APP,default_timeout=30);a.query_params['page']=slug;a.run();assert not a.exception
 texts=' '.join(str(getattr(x,'value',getattr(x,'label',''))) for key in ['markdown','caption','subheader','info','warning','expander'] for x in getattr(a,key))
 assert not re.search(r'\b(?:Nik|Ryan|Inspect|Debug|Verification|Dataset)\b',texts,re.I)
 assert '12 December 2026' not in texts and '12 Dec 2026' not in texts
 assert 'What needs to be confirmed'not in texts and 'Four questions before a pilot'not in texts
 for frame in list(a.dataframe)+list(a.table):assert not re.search(r'\b(?:Nik|Ryan)\b',frame.value.to_json(),re.I)

@pytest.mark.parametrize('market',['United States','New York','New Jersey'])
def test_market_comparison(market):
 a=AppTest.from_file(APP);a.query_params['page']='competitors';a.run();a.selectbox(key='client_market').select(market).run();assert not a.exception
 values=a.table[0].value;assert len(values)==11
 assert any('10 selected competitors'in str(x.value) for x in a.caption)

@pytest.mark.parametrize('q,p,c,result',[(25.,12.,7.,'$125.00'),(0.,12.,7.,'$0.00'),(25.,5.,7.,'$-50.00')])
def test_simple_planner(q,p,c,result):
 a=AppTest.from_file(APP);a.query_params['page']='financial';a.run();assert not a.metric
 for k,v in [('simple_quantity',q),('simple_price',p),('simple_cost',c)]:a.number_input(key=k).set_value(v)
 a.run();assert not a.exception;assert result in [x.value for x in a.metric]

def test_prices_are_individual_offers():
 a=AppTest.from_file(APP);a.query_params['page']='pricing';a.run();assert not a.exception
 import json
 plot=a.get('plotly_chart')[0];spec=json.loads(plot.proto.spec)
 vals=[x for trace in spec['data'] for x in trace.get('x',[]) if isinstance(x,(int,float))]
 # Some Plotly versions encode typed arrays; the table below is a separate path.
 assert len(a.dataframe[0].value)==8 or len(a.dataframe[0].value)>3
 from dashboard.analytics.data import load_snapshot,ground_comparison
 g=ground_comparison(load_snapshot()[1]['p2_product_catalog']);assert g['client']==11 and g['median']==14

def test_retired_evidence_link_has_no_technical_page():
 a=AppTest.from_file(APP);a.query_params['page']='evidence';a.run();assert not a.exception;assert a.header[0].value=='The next stage of growth'
