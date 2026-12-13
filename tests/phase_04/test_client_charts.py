import json,csv,base64
from pathlib import Path
import numpy as np
import pytest
from streamlit.testing.v1 import AppTest
from dashboard.analytics.data import load_snapshot,cohort
from dashboard.analytics.client_charts import ground_summary,business_models,website_comparison,menu_applications,platform_fees,growth_windows,order_volume_comparison
P=Path(__file__).resolve().parents[2]
@pytest.fixture(scope='module')
def t():return load_snapshot()[1]

def test_overview_prices_match_saved_benchmark(t):
 d=ground_summary(t);assert d['List price per lb'].tolist()==[11,14]

def test_models_cover_selected_competitors_and_reference(t):
 for market in ['United States','New York','New Jersey']:
  d=business_models(t,cohort(t,market));assert d.company_id.nunique()==11;assert set(d.Status)=={'Listed in profile','Not listed in profile'};assert len(d)==44
  assert set(d[d.company_id=='C001'].query('Status == "Listed in profile"')['Business model'])=={'Online retail','Producer / brand'}

def test_line_compares_actual_runs_without_invented_history(t):
 d=website_comparison(t,'United States');assert len(d)==4
 assert d[d.company_id=='C001'].performance_score.tolist()==pytest.approx([78,52])
 assert d[d.company_id=='C002'].performance_score.tolist()==pytest.approx([53,57])
 assert set(website_comparison(t,'New York').company_id)=={'C001'}

def test_menu_counts_are_19_distinct_supported_records(t):
 d=menu_applications(t['p2_restaurant_prospects']).set_index('Menu use').Restaurants.to_dict()
 assert d=={'Braised short rib':1,'Burgers / meatballs':8,'Steak dishes':8,'Steak sandwich':1,'Stir-fry':1}

def test_fees_at_contract_thresholds(t):
 d=platform_fees(t)
 def value(eid,sales):return d[(d.equipment_id==eid)&(d['Monthly sales used for calculation ($)']==sales)]['Published platform charge ($/month)'].iloc[0]
 assert value('FE304',0)==64.95 and value('FE305',4000)==75
 assert value('FE306',0)==85 and value('FE306',1000)==85 and value('FE306',2000)==160 and value('FE306',4000)==185
 assert set(d.equipment_id)=={'FE304','FE305','FE306'}

def test_windows_are_proposals_from_original_periods(t):
 d=growth_windows(t);assert d['Start day'].tolist()==[1,31,61];assert d['End day'].tolist()==[30,60,90];assert d['Window length'].tolist()==[30,30,30]

def test_quantity_lines_are_user_calculations_only():
 assert order_volume_comparison(None,None,None).empty and order_volume_comparison(0,12,7).empty
 d=order_volume_comparison(25,12,7)
 assert len(d)==42;assert d[d.Series=='Sales revenue']['Amount ($)'].max()==600;assert d[d.Series=='Product cost']['Amount ($)'].max()==350

@pytest.mark.parametrize('slug,minimum',[('pricing',1),('marketing',1),('sales',1),('freezer',2),('plan',1)])
def test_comparisons_visible_without_technical_controls(slug,minimum):
 a=AppTest.from_file(P/'app.py');a.query_params['page']=slug;a.run();assert not a.exception;assert len(a.get('plotly_chart'))>=minimum

def test_financial_line_after_entered_values():
 a=AppTest.from_file(P/'app.py');a.query_params['page']='financial';a.run();assert not a.get('plotly_chart')
 for key,v in [('simple_quantity',25.),('simple_price',12.),('simple_cost',7.)]:a.number_input(key=key).set_value(v)
 a.run();assert not a.exception;assert len(a.get('plotly_chart'))==1

def test_ground_bars_do_not_stack_pack_unit_prices():
 a=AppTest.from_file(P/'app.py');a.query_params['page']='pricing';a.run();spec=json.loads(a.get('plotly_chart')[0].proto.spec);values=[]
 for trace in spec['data']:
  xs=trace['x'];values.extend(np.frombuffer(base64.b64decode(xs['bdata']),dtype=xs['dtype']).tolist() if isinstance(xs,dict) else xs)
 assert sorted(values)==[11,12.9,13.75,14,14.9875,14.99,15]
