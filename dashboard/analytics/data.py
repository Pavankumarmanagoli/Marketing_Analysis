"""Load the public client-facing research snapshot."""

from pathlib import Path
import json,hashlib
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
def load_snapshot():
 p=ROOT/'data/dashboard/dashboard_snapshot.json';s=json.loads(p.read_text());t={k:pd.DataFrame(v) for k,v in s['tables'].items()}
 assert t['evidence_index'].evidence_key.is_unique
 assert not t['market_membership'].duplicated(['market','company_id']).any()
 return s,t

def cohort(t,market):return set(t['market_membership'].loc[t['market_membership'].market==market,'company_id'])
def company_names(t):return t['company_dimension'].set_index('company_id').company_name.to_dict()
def ground_comparison(frame):
 f=frame[(frame.cut=='ground beef') & frame.list_usd_per_lb.notna() & (frame.comparison_eligibility=='nominal_package_comparable')].copy()
 # The saved cohort eligibility labels differ by offer; use explicit published peer bindings.
 ids=['P207','P209','P212','PX001'];f=frame[frame.product_id.isin(ids)&frame.list_usd_per_lb.notna()]
 client=f[f.company_id=='C001'].list_usd_per_lb;peer=f[f.company_id!='C001'].list_usd_per_lb
 if client.empty or peer.empty:return None
 med=float(peer.median());price=float(client.iloc[0]);return {'client':price,'median':med,'variance':price/med-1,'peers':int(len(peer)),'records':f.product_id.tolist()}

def record_class(row):
 text=' '.join(str(row.get(k,'')) for k in ['category','source_lineage_category','verification_status','quality_note','client_presentation_eligibility']).lower()
 if 'stakeholder' in text:return 'Stakeholder guidance'
 if str(row.get('evidence_supported','')).lower()!='true':return 'Unavailable'
 if str(row.get('independent_corroboration','')).lower()=='true':return 'Narrow independent corroboration'
 if 'historical' in text:return 'Historical / qualified'
 return 'Source-supported / company-reported'

def filter_rows(df,t,scope,company=True,product=False,dates=True,evidence=True,market=True):
 out=df.copy()
 if company and 'company_id'in out:
  ids=set(scope['companies'])|{'C001'}
  if market:ids &= cohort(t,scope['market'])
  out=out[out.company_id.isin(ids)]
 if product:
  if scope['cuts'] and 'cut'in out:out=out[out.cut.isin(scope['cuts'])]
  if scope['channels'] and 'channel'in out:out=out[out.channel.isin(scope['channels'])]
 if scope['business_types'] and company and 'company_id'in out:
  master=t['company_dimension'];ids=set(master[master.company_types.fillna('').apply(lambda v:any(x in v for x in scope['business_types']))].company_id)|{'C001'};out=out[out.company_id.isin(ids)]
 datecol=next((x for x in ['observed_date','observation_date','measured_at','collected_date'] if x in out),None)
 if dates and datecol:
  ds=pd.to_datetime(out[datecol],errors='coerce',utc=True).dt.date;lo,hi=scope['dates'];out=out[ds.isna()|((ds>=lo)&(ds<=hi))]
 if evidence and (scope['classes'] or scope['verification']):
  ev=t['evidence_index'].copy();ev['_class']=ev.apply(record_class,axis=1)
  if scope['classes']:ev=ev[ev['_class'].isin(scope['classes'])]
  if scope['verification']:ev=ev[ev.verification_status.isin(scope['verification'])]
  eligible=set(ev.evidence_key);cols=[x for x in ['evidence_ids','evidence_id','source_evidence_ids','observation_id'] if x in out]
  if cols:out=out[out.apply(lambda r:any(any(v in eligible for v in str(r[c]).split('|')) for c in cols),axis=1)]
 return out.reset_index(drop=True)

def region_rows(df,market,field='location'):
 if market=='United States':return df.copy()
 state='NY' if market=='New York' else 'NJ'
 if 'state'in df:return df[df.state==state].copy()
 if field in df:return df[df[field].fillna('').str.contains(r'\b'+state+r'\b',regex=True)].copy()
 return df.copy()

def counts(t):
 p=t['p2_product_catalog'];r=t['p2_restaurant_prospects'];return {'national_competitors':len(cohort(t,'United States')-{'C001'}),'ny_competitors':len(cohort(t,'New York')-{'C001'}),'nj_competitors':len(cohort(t,'New Jersey')-{'C001'}),'unique_competitors':t['market_membership'].query('role == "Competitor"').company_id.nunique(),'offers':p.product_id.nunique(),'sellers':p.company_id.nunique(),'price_supported':int((p.verification_status!='source_unavailable').sum()),'point_prices':int(p.list_usd_per_lb.notna().sum()),'intervals':int(p.usd_per_lb_low.notna().sum()),'lab_runs':len(t['p2_website_measurements']),'sites':t['p2_website_measurements'].company_id.nunique(),'regional_firms':t['p2_distribution_network'].company_id.nunique(),'restaurants':len(r),'menu_supported':int((r.qualification_gate=='Source-supported menu fit').sum()),'cases':len(t['p3a_implementation_cases']),'equipment':len(t['p3a_equipment_suppliers']),'priced_equipment':int(t['p3a_equipment_suppliers'].hardware_usd.notna().sum()),'hosts':len(t['p3a_location_opportunities']),'rules':len(t['p3a_regulatory_requirements']),'evidence':t['evidence_index'].evidence_key.nunique(),'inherited_evidence':int((t['evidence_index'].source_phase!='phase_04').sum()),'pillars':len(t['growth_pillars']),'effort_low':int(t['growth_roadmap'].nik_effort_low_hours.sum()),'effort_high':int(t['growth_roadmap'].nik_effort_high_hours.sum())}
