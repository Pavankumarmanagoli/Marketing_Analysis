from pathlib import Path
import math
import pytest
from streamlit.testing.v1 import AppTest
from dashboard.financial.client_planning import investment_scenario
from dashboard.analytics.data import load_snapshot
P=Path(__file__).resolve().parents[2]

def app(slug):
 a=AppTest.from_file(P/'app.py',default_timeout=30);a.query_params['page']=slug;a.run();assert not a.exception;return a

def test_overview_explains_the_direction_without_repeating_the_price_chart():
 a=app('executive');text=' '.join(x.value for x in a.markdown)
 assert 'Strengthen existing sales' in text and 'staffed freezer host' in text and '$11/lb' in text and '8 burger' in text
 assert len(a.table[0].value)==4 and not a.get('plotly_chart')
 assert not any('research-supported growth plan' in c.value or 'internal business figures' in c.value for c in a.caption)

def test_comparison_selection_keeps_reference_and_selected_peer():
 a=app('competitors');a.selectbox(key='client_competitor').select('C002').run()
 assert a.table[0].value.Company.tolist()==['Dizzy Creek Craft Beef','Snake River Farms']
 assert len(a.get('plotly_chart'))==1

def test_all_primary_navigation_is_visible():
 a=app('executive');assert len(a.radio(key='nav_page').options)==9;assert 'Four-Brand Product Comparison' in a.radio(key='nav_page').options
 a.radio(key='nav_page').set_value('Freezer retail').run();assert not a.exception;assert a.query_params['page']=='freezer'

def test_freezer_retains_closed_case_and_distinct_formats():
 a=app('freezer');assert len(a.table[0].value)==4
 text=' '.join(x.value for x in a.markdown)
 assert 'Applestone' in text and 'Marfa' in text and 'Dreamy 280' in text and 'Defer a standalone pod' in text
 assert any('25 lb' in x.value for x in app('sales').markdown)

def test_investment_does_not_invent_missing_values():
 assert investment_scenario(100,10,5,1,None,1000) is None
 a=app('financial');assert not a.metric and not a.get('plotly_chart')

def test_investment_break_even_and_recovery_by_independent_cash_identity():
 r=investment_scenario(100,12,7,1,200,1000)
 assert r['revenue']==1200 and r['expenses']==1000 and r['monthly_contribution']==200
 assert r['break_even_lb']==50 and r['recovery_months']==5
 assert r['cash_curve'].iloc[5,1]==0 and r['cash_curve'].iloc[4,1]==-200
 # At break-even revenue exactly equals all entered recurring expenses.
 q=r['break_even_lb'];assert q*12==q*(7+1)+200

@pytest.mark.parametrize('q,p,c,v,f,i',[(0,12,7,1,200,1000),(100,7,7,0,200,1000),(100,6,7,0,200,1000)])
def test_nonpositive_cases_never_claim_cash_recovery(q,p,c,v,f,i):
 r=investment_scenario(q,p,c,v,f,i);assert r['monthly_contribution']<=0 and r['recovery_months'] is None
 if p<=c+v:assert r['break_even_lb'] is None

@pytest.mark.parametrize('bad',[None,-1,math.inf,math.nan,True])
def test_invalid_or_unknown_inputs_do_not_become_outputs(bad):
 assert investment_scenario(100,12,7,1,200,bad) is None

def test_investment_ui_handles_entered_scenario():
 a=app('financial')
 for key,value in [('investment_q',100.),('investment_price',12.),('investment_cost',7.),('investment_variable',1.),('investment_fixed',200.),('investment_initial',1000.)]:a.number_input(key=key).set_value(value)
 a.run();assert not a.exception
 assert '$200.00' in [m.value for m in a.metric] and '50.0 lb' in [m.value for m in a.metric] and '5.0 months' in [m.value for m in a.metric]
 assert len(a.get('plotly_chart'))==1

def test_regional_restaurant_map_counts_only_ny_nj_saved_records():
 _,t=load_snapshot();d=t['p2_restaurant_prospects'].query('qualification_gate == "Source-supported menu fit"');states=d.location.str.extract(r'\b(NY|NJ)\b',expand=False)
 assert states.notna().any();assert states.value_counts().sum()<=19
 a=app('sales');assert len(a.get('plotly_chart'))==2


def test_geographic_display_does_not_expand_longitudes_to_zero():
 from dashboard.components.geo import state_map
 f=state_map({'NY':13,'NJ':6},'Prospects')
 assert f.layout.xaxis.range[1]<-70 and f.layout.xaxis.range[0]>-81
 assert f.layout.yaxis.range[0]>38 and f.layout.yaxis.range[1]<46
