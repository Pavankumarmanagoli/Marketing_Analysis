"""Small chart-ready views derived from the preserved research, not performance estimates."""
import re
import pandas as pd
from dashboard.analytics.data import ground_comparison,company_names


def ground_summary(t):
    g=ground_comparison(t['p2_product_catalog'])
    return pd.DataFrame([
        {'Comparison':'Dizzy Creek','List price per lb':g['client'],'Series':'Dizzy Creek'},
        {'Comparison':f"Selected peer median (n={g['peers']})",'List price per lb':g['median'],'Series':'Selected peers'},
    ])


def business_models(t,ids):
    selected=t['company_dimension'][t['company_dimension'].company_id.isin(ids)]
    patterns={'Online retail':r'online retailer','Trade supply':r'foodservice supplier','Producer / brand':r'producer|brand','Distribution':r'distributor'}
    rows=[]
    for r in selected.to_dict('records'):
        for model,pattern in patterns.items():
            listed=bool(re.search(pattern,r['company_types'],re.I))
            status='Listed in profile' if listed else 'Not listed in profile'
            rows.append({'Company':r['company_name'],'Business model':model,'Status':status,
                         'Highlight':'Dizzy Creek' if listed and r['company_id']=='C001' else 'Selected peers' if listed else 'Not listed',
                         'Description':r['company_types'],'company_id':r['company_id']})
    return pd.DataFrame(rows)


def website_comparison(t,market):
    # The principal national reference is shown only in the national view.
    ids=['C001','C002'] if market=='United States' else ['C001']
    d=t['p2_website_measurements'];d=d[d.company_id.isin(ids)].copy()
    d['Company']=d.company_id.map(company_names(t))
    d['Test']=d.run_number.map(lambda n:f'Test {int(n)}')
    return d.sort_values(['company_id','run_number'])


def menu_applications(d):
    ground={'R203','R204','R206','R211','R212','R214','R219','R220'}
    special={'R208':'Stir-fry','R210':'Steak sandwich','R218':'Braised short rib'}
    supported=d[d.qualification_gate=='Source-supported menu fit'].copy()
    supported['Menu use']=supported.prospect_id.map(lambda x:'Burgers / meatballs' if x in ground else special.get(x,'Steak dishes'))
    return supported.groupby('Menu use').prospect_id.nunique().reset_index(name='Restaurants').sort_values('Restaurants')


def platform_fees(t):
    e=t['p3a_equipment_suppliers'];e=e.dropna(subset=['monthly_flat_usd','platform_rate','platform_min_usd','platform_max_usd'])
    x=set(range(0,6001,250))
    for r in e.to_dict('records'):
        if r['platform_rate']>0:x.update([r['platform_min_usd']/r['platform_rate'],r['platform_max_usd']/r['platform_rate']])
    rows=[]
    for r in e.to_dict('records'):
        for sales in sorted(x):
            variable=max(r['platform_min_usd'],min(r['platform_max_usd'],sales*r['platform_rate'])) if r['platform_rate'] else 0
            rows.append({'Equipment':r['model'],'Monthly sales used for calculation ($)':float(sales),
                         'Published platform charge ($/month)':float(r['monthly_flat_usd']+variable),'equipment_id':r['equipment_id']})
    return pd.DataFrame(rows)


def growth_windows(t):
    rows=[]
    labels={'Days1-30':'Improve product information','Days31-60':'Test marketing and sales','Days61-90':'Review results and refine'}
    for period in t['growth_roadmap'].period.drop_duplicates():
        match=re.fullmatch(r'Days(\d+)-(\d+)',period)
        if match:
            start,end=map(int,match.groups())
            rows.append({'Stage':labels.get(period,period),'Start day':start,'Window length':end-start+1,'End day':end,'Period':f'Days {start}–{end}'})
    return pd.DataFrame(rows)


def order_volume_comparison(quantity,price,cost):
    if quantity is None or price is None or cost is None or quantity<=0:return pd.DataFrame()
    quantities=[quantity*i/10 for i in range(21)]
    return pd.DataFrame([{'Quantity sold (lb)':q,'Amount ($)':q*rate,'Series':series}
                         for series,rate in [('Sales revenue',price),('Product cost',cost)] for q in quantities])

# Explicit channel bindings from the preserved company and service descriptions.
# Unlisted means not established in this review, never proof that a channel is absent.
CHANNEL_BINDINGS={
 'Online retail':{'C001','C002','C004','C005','C006','C007','C008','C009','C010','C011','C014','C015','C018','C019','C022','C023','C024','C025','C027','C028'},
 'Trade supply':{'C002','C003','C004','C006','C008','C011','C012','C013','C014','C016','C017','C018','C019','C021','C022','C023','C024','C025','C026','C027','C029'},
 'Gifting':{'C001','C002','C005','C007','C008','C009','C010'},
 'Repeat programmes':{'C002','C005','C006','C008','C009'},
}

def channel_comparison(t,market,ids):
 names=company_names(t);peers=set(ids)-{'C001'}
 channels=list(CHANNEL_BINDINGS) if market=='United States' else ['Online retail','Trade supply']
 return pd.DataFrame([{'Channel':channel,'Peers':len(peers&CHANNEL_BINDINGS[channel]),
                       'Businesses':', '.join(names[i] for i in sorted(peers&CHANNEL_BINDINGS[channel])) or 'Not listed in reviewed profiles',
                       'Dizzy Creek':'Also listed by Dizzy Creek' if 'C001' in CHANNEL_BINDINGS[channel] else 'Not listed by Dizzy Creek',
                       'Selected peers':len(peers)} for channel in channels])


def pricing_coverage(t,market,cut):
 names=company_names(t)
 from dashboard.analytics.data import cohort
 selected=cohort(t,market);p=t['p2_product_catalog'];p=p[(p.cut==cut)&p.company_id.isin(selected)]
 rows=[]
 for cid in sorted(selected,key=lambda k:(k!='C001',names[k])):
  d=p[p.company_id==cid];points=d.list_usd_per_lb.dropna()
  if len(points):
   low,high=float(points.min()),float(points.max());price=f'${low:,.2f}' if low==high else f'${low:,.2f}–${high:,.2f}';status='Listed price'
  elif d.usd_per_lb_low.notna().any():
   low=float(d.usd_per_lb_low.min());high=float(d.usd_per_lb_high.max());price=f'${low:,.2f}–${high:,.2f}';status='Stated-weight range'
  elif d.listed_price_usd.notna().any():price='—';status='Pack price only'
  else:price='—';status='Price unavailable'
  rows.append({'company_id':cid,'Company':names[cid],'Price per lb ($)':price,'Price coverage':status})
 return pd.DataFrame(rows)
