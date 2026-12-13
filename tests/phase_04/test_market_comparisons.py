from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from dashboard.analytics.data import load_snapshot,cohort
from dashboard.analytics.client_charts import channel_comparison,pricing_coverage
from dashboard.components.geo import state_map
P=Path(__file__).resolve().parents[2]
@pytest.fixture(scope='module')
def t():return load_snapshot()[1]

def test_channel_counts_are_selected_peer_counts(t):
 d=channel_comparison(t,'United States',cohort(t,'United States')).set_index('Channel')
 assert d.Peers.to_dict()=={'Online retail':9,'Trade supply':6,'Gifting':6,'Repeat programmes':5}
 assert d['Selected peers'].eq(10).all()
 assert d.loc['Online retail','Dizzy Creek']=='Also listed by Dizzy Creek'
 assert d.loc['Trade supply','Dizzy Creek']=='Not listed by Dizzy Creek'
 one=channel_comparison(t,'United States',{'C001','C003'}).set_index('Channel')
 assert one.loc['Trade supply','Peers']==1 and one.loc['Online retail','Peers']==0

@pytest.mark.parametrize('market,retail,trade',[('New York',4,8),('New Jersey',7,9)])
def test_regional_channels_use_supported_service_models(t,market,retail,trade):
 d=channel_comparison(t,market,cohort(t,market)).set_index('Channel')
 assert d.Peers.to_dict()=={'Online retail':retail,'Trade supply':trade}
 assert 'Gifting' not in d.index

@pytest.mark.parametrize('market',['United States','New York','New Jersey'])
def test_every_selected_company_has_a_price_status(t,market):
 for cut in t['p2_product_catalog'].cut.unique():
  d=pricing_coverage(t,market,cut)
  assert len(d)==11 and set(d.company_id)==cohort(t,market)
  assert d.iloc[0].company_id=='C001'
  assert d.loc[d['Price coverage']=='Price unavailable','Price per lb ($)'].eq('—').all()

def test_ground_coverage_keeps_additional_nonidentical_offers(t):
 d=pricing_coverage(t,'United States','ground beef').set_index('company_id')
 assert d.loc['C007','Price per lb ($)']=='$15.00'
 assert d.loc['C003','Price coverage']=='Price unavailable'
 assert d.loc['C001','Price per lb ($)']=='$11.00'

def test_map_labels_distinguish_the_two_opportunity_types():
 f=state_map({'NY':13,'NJ':6},'Opportunities',secondary_counts={'NY':2,'NJ':6})
 texts=[s for trace in f.data for s in (trace.text or [])]
 assert any('13 restaurant prospects' in x and '2 host examples' in x for x in texts)
 assert any('6 restaurant prospects' in x and '6 host examples' in x for x in texts)

@pytest.mark.parametrize('market',['United States','New York','New Jersey'])
def test_market_chart_and_price_coverage_render(t,market):
 a=AppTest.from_file(P/'app.py');a.query_params['page']='competitors';a.run();a.selectbox(key='client_market').select(market).run()
 assert not a.exception and len(a.get('plotly_chart'))==1 and len(a.table[0].value)==11
 a=AppTest.from_file(P/'app.py');a.query_params['page']='pricing';a.run();a.selectbox(key='client_market').select(market).run()
 assert not a.exception and len(a.table[0].value)==11
