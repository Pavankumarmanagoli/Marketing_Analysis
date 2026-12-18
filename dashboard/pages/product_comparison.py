"""Client-facing four-brand reference catalog, kept separate from historical research."""
from pathlib import Path
import json
import pandas as pd
import streamlit as st
CATALOG=Path(__file__).resolve().parents[2]/'data/processed/product_comparison/catalog.json'

def _price(r):
 if r['standard_usd_lb'] is not None:return f"${r['standard_usd_lb']:,.2f}"
 if r['standard_usd_lb_low'] is not None:return f"${r['standard_usd_lb_low']:,.2f}–${r['standard_usd_lb_high']:,.2f}"
 return 'Not applicable' if r['species']=='Nonfood' else 'Weight not verified'

def _show(rows):
 display=[]
 for r in rows:
  w=f"{r['weight_lb']:g} lb" if r['weight_lb'] is not None else f"{r['weight_min_lb']:g}–{r['weight_max_lb']:g} lb" if r['weight_min_lb'] is not None else 'Not verified'
  display.append({'Brand':r['brand_name'],'Product':r['title'],'Website variant / sold as':r['variant'],'Classification':r['classification'],'Cut / portion':r['cut'],'Standard website pack price':r['standard_pack_price'],'Current selling price':r['current_pack_price'],'Price basis':r['price_basis'],'Documented pack weight':w,'Standard price per lb':_price(r),'Weight reference':r['weight_text'] or r['weight_basis'],'Status':r['stock_status'],'Source':r['url']})
 st.dataframe(pd.DataFrame(display),hide_index=True,width='stretch',column_config={'Source':st.column_config.LinkColumn('Official product page'),'Standard website pack price':st.column_config.NumberColumn(format='$%.2f'),'Current selling price':st.column_config.NumberColumn(format='$%.2f')})

def render(t=None,scope=None):
 st.header('Four-Brand Product Comparison')
 if not CATALOG.exists():st.info('The catalog is being prepared.');return
 d=json.loads(CATALOG.read_text());st.write('Compare every discovered Dizzy Creek product with official public listings from Pat LaFrieda, Master Purveyors and Snake River Farms.')
 st.caption('Standard uses the published regular/reference pack price when available; the current selling price is shown separately. Prices are an observed snapshot. Weight is never inferred from an unspecified number of cuts.')
 a,b=st.tabs(['Compare a Dizzy Creek product','Browse all catalog offers'])
 with a:
  choices={p['id']:p for p in d['dizzy_products']};key=st.selectbox('Choose any Dizzy Creek product',list(choices),format_func=lambda x:choices[x]['title']);p=choices[key]
  st.caption(f"All {len(choices)} Dizzy Creek product pages are retained. Same-cut references can differ in grade, breed, aging, form and pack size. Bundles are not single-cut equivalents.")
  for brand in d['brands']:
   st.subheader(brand['name'])
   rows=[r for r in d['offers'] if (r['product_id']==key if brand['id']=='dc' else r['brand']==brand['id'] and (r['cut']==p['cut'] or p['cut']=='Brisket' and r['cut'] in ['Brisket flat','Brisket point']) and r['species']==p['species'] and not r['restricted_offer'])]
   if rows:_show(rows)
   else:
    review=d['gap_reviews'].get(brand['id']+'|'+p['cut'],{});st.write(review.get('status','Public listing not yet verified'))
    for r in review.get('references',[]):st.markdown(f"[{r['title']}]({r['url']}) — {r['note']}")
 with b:
  c1,c2=st.columns(2);brand=c1.selectbox('Brand',['all']+[x['id'] for x in d['brands']],format_func=lambda x:'All brands' if x=='all' else next(v['name'] for v in d['brands'] if v['id']==x));q=c2.text_input('Find a product or cut')
  rows=[r for r in d['offers'] if (brand=='all' or r['brand']==brand) and (not q or q.lower() in ' '.join(str(r[k]) for k in ['title','variant','cut','classification']).lower())];_show(rows)
 st.download_button('Download all catalog offers',CATALOG.with_name('catalog.csv').read_bytes(),'four-brand-product-comparison.csv','text/csv')
 st.caption('No current public listing found means no current listing was located in the sources reviewed; private supply may still be possible. Brochure, third-party and historical mentions are distinguished from official retail prices.')
