"""Client presentation views. Audit data remains in the analytical layer, outside the UI."""
import re,html,textwrap
import pandas as pd
import streamlit as st
import plotly.express as px
from dashboard.analytics.data import cohort,company_names,ground_comparison
from dashboard.components.ui import csv_bytes
from dashboard.components.client_story import recommendation,cards,action
from dashboard.analytics.client_charts import ground_summary,business_models,website_comparison,menu_applications,platform_fees,growth_windows,order_volume_comparison,channel_comparison,pricing_coverage

BURG='#792F42';BLUE='#7896A5'
def professional(text):
 if not isinstance(text,str):return text
 text=re.sub(r"\bNik['’]s\b",'Marketing partner’s',text,flags=re.I)
 text=re.sub(r"\bRyan['’]s\b",'Business management’s',text,flags=re.I)
 text=re.sub(r'\bNik\b','Marketing partner',text,flags=re.I)
 text=re.sub(r'\bRyan\b','Business management',text,flags=re.I)
 text=re.sub(r'\b(?:evidence|verification)_?ids?\b','',text,flags=re.I)
 for short,long in [('DTC','Direct to consumer'),('CTA','enquiry link'),('SKU','product'),('ROI','return on spending')]:text=re.sub(r'\b'+short+r'\b',long,text)
 text=re.sub(r'\s*retained from Phase\s*1','',text,flags=re.I)
 for aside in ['; no effectiveness measured','; no owned Direct to consumer conversion assumption','; box reviews do not establish sales volume']:text=text.replace(aside,'')
 return text

def intro(title,summary):st.header(title);st.write(summary)
def next_step(text):st.markdown('<div class="next-step"><strong>Recommended next step</strong><p>'+html.escape(professional(text))+'</p></div>',unsafe_allow_html=True)
def small_note(text):st.caption(professional(text))
def metrics(items):
 for col,(label,value) in zip(st.columns(len(items)),items):col.metric(label,value)
def chart(fig,key,note=None,height=360):
 title=fig.layout.title.text or ''
 if '<br>' not in title:fig.update_layout(title_text='<br>'.join(textwrap.wrap(title,36)))
 fig.update_layout(font=dict(family='Arial',size=14,color='#243746'),paper_bgcolor='white',plot_bgcolor='white',margin=dict(l=12,r=40,t=58,b=45),height=height,title=dict(font=dict(size=17),x=0),colorway=[BURG,BLUE,'#425E6E'],legend=dict(orientation='h',y=-.25,title_text=''))
 if fig.layout.xaxis.visible is not False:fig.update_xaxes(showgrid=True,gridcolor='#EDF0F3',rangemode='tozero')
 fig.update_yaxes(showgrid=False)
 st.plotly_chart(fig,key=key,width='stretch',config={'displayModeBar':False,'displaylogo':False,'toImageButtonOptions':{'format':'png','filename':key}})
 if note:small_note(note)
def directory(df,key,labels,heading='View details',expanded=False):
 display=df[[c for c in labels if c in df]].copy().rename(columns=labels)
 display=display.map(professional)
 display=display.replace('',None)
 with st.expander(heading,expanded=expanded):
  q=st.text_input('Search',key=key+'_search',placeholder='Search this list') if len(display)>12 else ''
  if q:display=display[display.astype(str).apply(lambda c:c.str.contains(q,case=False,regex=False)).any(axis=1)]
  if display.empty:st.write('No matches. Try a broader search.');return
  style=display.style.format(na_rep='—',precision=2).hide(axis='index')
  if 'Company' in display:
   style=style.apply(lambda row:['background-color: #F1E4E8; color: #62283A; font-weight: 600' if row['Company']=='Dizzy Creek Craft Beef' else '' for _ in row],axis=1)
  if key in {'executive_agenda','client_national','client_regional','marketing_service','sales_channels','freezer_models','freezer_hosts','plan_roles','price_coverage'}:st.table(style)
  else:st.dataframe(style,width='stretch',hide_index=True,height=min(420,60+len(display)*36))
  if key not in {'executive_agenda','marketing_service','sales_channels','freezer_models','plan_roles'}:st.download_button('Download this list',csv_bytes(display),key+'.csv','text/csv',key=key+'_download')
 return display

def offers(t,market):return t['p2_product_catalog'][t['p2_product_catalog'].company_id.isin(cohort(t,market))].copy()

def overview(t,s):
 intro('The next stage of growth','Build on ranch-direct American Wagyu, an existing product range and clear opportunities to improve how customers discover, understand and buy the beef.')
 recommendation('Strategic recommendation','Strengthen existing sales. Develop restaurant demand. Investigate one staffed freezer host.','Start with product clarity and focused customer development. Defer automated equipment and a standalone retail pod until a smaller outlet demonstrates paid demand and complete operating economics.')
 cards([
  ('Price position','$11/lb ground beef','The selected three-peer median is $14/lb. Use the comparison to sharpen product and price positioning.'),
  ('Restaurant development','8 burger or meatball applications','Within 19 menu-fit prospects, ground-based dishes provide a focused starting point for the existing ground and patty range.'),
  ('Retail expansion','Staffed host before automation','Assess a partner checkout model, with a focus on host terms, product fit and replenishment costs.')])
 small_note('Sources: public product listings, restaurant menus and freezer retail examples. Price comparisons vary by specification and delivery.')
 st.markdown('### Existing strengths to build on')
 st.write('Dizzy Creek presents a ranch-direct American Wagyu proposition, case collections, mixed bundles, bulk shares and gifting. Ground beef, patties, chuck, brisket, sirloin tips and short ribs provide several meal-use propositions beyond premium steaks.')
 st.markdown('### Where growth work should concentrate')
 directory(pd.DataFrame([
  {'Opportunity':'Make existing products easier to buy','Why it matters':'Product naming issues and unclear pack/use information create avoidable uncertainty.','First action':'Correct product details and strengthen cut guides and trade enquiries.','Measure':'Product-to-purchase activity; qualified trade enquiries.'},
  {'Opportunity':'Develop repeatable restaurant orders','Why it matters':'Published menus identify relevant burger, meatball and steak applications.','First action':'Prepare a small use-led shortlist, specifications and a costed sampling plan.','Measure':'First paid orders, repeat paid orders and delivered contribution.'},
  {'Opportunity':'Give secondary cuts a clear purpose','Why it matters':'Existing cuts can be presented around burgers, quick cooking and slow cooking.','First action':'Test meal-use content and one existing product proposition.','Measure':'Pounds sold by cut, inventory age and contribution after fulfilment.'},
  {'Opportunity':'Explore one additional retail outlet','Why it matters':'Staffed hosts can test take-home packs before adding automation.','First action':'Assess one compact NY/NJ host and replenishment arrangement.','Measure':'Paid sell-through, host reorders and incremental cash contribution.'},
 ]),'executive_agenda',{'Opportunity':'Growth opportunity','Why it matters':'Commercial rationale','First action':'Recommended action','Measure':'How to measure'},'The commercial agenda',True)


def competitors(t,s):
 market=s['market'];ids=cohort(t,market);names=company_names(t)
 intro('Competitor comparison',f'How selected businesses in {market} present their products, reach customers and support buying decisions.')
 st.caption(f"{len(ids-{'C001'})} selected competitors in this market. Dizzy Creek remains the reference company.")
 if market=='United States':
  cards([('Dizzy Creek today','Ranch-direct American Wagyu','Case collections, bundles, bulk shares and gifting provide an existing offer to strengthen.'),('Competitive lesson','Make buying paths explicit','Snake River Farms combines education with retention programmes. Allen Brothers separates chef and consumer paths.'),('Recommended response','Adapt the practice at a smaller scale','Prioritise cut education, a clear trade enquiry route and useful reorder reminders before adding a full subscription programme.')])
 else:
  cards([('Dizzy Creek today','A distinct ranch-direct proposition','Online sales are documented. A local wholesale delivery route has not been established.'),('Competitive lesson','Service detail matters to trade buyers','Regional businesses publish different product specialisms, account models and delivery territories.'),('Recommended response','Sell a clear product-and-service offer','Lead with the cut, pack, available supply and delivered price. A website shipping claim does not establish a local truck route.')])
 choices=t['company_dimension'];choices=choices[choices.company_id.isin(ids-{'C001'})]
 choice=st.selectbox('Compare with',['All selected competitors']+choices.company_id.tolist(),format_func=lambda x:x if x=='All selected competitors' else names[x],key='client_competitor');chosen=ids if choice=='All selected competitors' else {'C001',choice}
 channels=channel_comparison(t,market,chosen)
 fig=px.bar(channels,x='Peers',y='Channel',orientation='h',color='Dizzy Creek',text='Peers',hover_data={'Businesses':True,'Selected peers':True,'Dizzy Creek':False},color_discrete_map={'Also listed by Dizzy Creek':BURG,'Not listed by Dizzy Creek':BLUE},labels={'Peers':'Selected peers','Channel':''},title='Where competitors reach their customers')
 fig.update_layout(showlegend=False);fig.update_traces(textposition='inside');fig.update_xaxes(range=[0,max(1,len(chosen)-1)],dtick=1 if len(chosen)<5 else 2);fig.update_yaxes(categoryorder='array',categoryarray=list(reversed(channels.Channel.tolist())))
 chart(fig,'market_channel_comparison','Source: published channels, including linked retail partners. Burgundy: also listed by Dizzy Creek. Counts cover selected peers.')
 if market=='United States':st.write('**Opportunity:** strengthen the trade enquiry and reorder paths alongside existing online retail and gifting.')
 else:st.write('**Opportunity:** define a product, price and delivery offer suited to regional trade buyers.')

 if market=='United States':
  d=t['p2_company_metrics'];d=d[d.company_id.isin(chosen)].copy();d['_ref']=d.company_id!='C001';d=d.sort_values('_ref')
  directory(d,'client_national',{'company_name':'Company','business_model':'Product positioning','channels':'How customers buy','acquisition_retention':'Marketing and repeat-purchase approach'},'What each business does differently',True)
  practices=[('Snake River Farms','Cut and grade education; recipes','Create practical preparation guides linked to existing products.'),('Crowd Cow','Gifts by recipient and budget; supplier stories','Make current gifts and bundles easier to choose by occasion.'),('KC Cattle Company','Mixed boxes including ground, chuck and sirloin','Merchandise secondary cuts around complete meal uses.'),('Allen Brothers','Separate chef and household buying paths','Create a concise trade enquiry page with product specifications.')]
 else:
  d=t['p2_distribution_network'];d=d[d.company_id.isin(chosen)].copy()
  ref=pd.DataFrame([{'company_name':names['C001'],'published_products':'Ranch-direct American Wagyu; ground, patties, tips and braising cuts','published_service':'Online case collections and bundles; regional wholesale route not established'}]);d=pd.concat([ref,d],ignore_index=True)
  directory(d,'client_regional',{'company_name':'Company','published_products':'Product proposition','published_service':'How the business serves customers'},'Compare regional offers and service models',True)
  practices=[('Piccinini Bros' if market=='New York' else 'Fossil Farms','Published refrigerated territory' if market=='New York' else 'Published multi-state foodservice coverage','Define viable customer stops and cold-chain service before promising delivery.'),('Master Purveyors' if market=='New York' else 'Marx Foodservice','Named burger blends' if market=='New York' else 'Separate van and case-shipping models','Use a specific product proposition and compare fully delivered costs.'),('Regional specialists','Different retail and foodservice models','Treat a competitor as a possible channel only after a separate commercial fit assessment.')]
 st.markdown('### Practices Dizzy Creek could realistically adopt')
 for firm,practice,adaptation in practices:st.markdown(f'**{firm} — {practice}.** {adaptation}')
 small_note('Sources: published company programmes and service pages.')


def pricing(t,s):
 intro('Product pricing','Compare advertised prices by product and pack size.')
 p=offers(t,s['market']);cut=st.selectbox('Choose a product',sorted(p.cut.unique()),index=sorted(p.cut.unique()).index('ground beef') if 'ground beef'in p.cut.values else 0,key='client_cut');p=p[p.cut==cut].copy();p['Company']=p.company_id.map(company_names(t));points=p[p.list_usd_per_lb.notna()].copy();points['Type']=points.company_id.map(lambda x:'Dizzy Creek' if x=='C001' else 'Selected peer')
 if len(points):
  g=ground_comparison(p) if cut=='ground beef' else None
  shown=points.drop_duplicates(['company_id','list_usd_per_lb']).sort_values('list_usd_per_lb').copy()
  shown['Offer']=shown['Company'] if shown.Company.is_unique else shown['Company']+' · '+shown.product_name.str.slice(0,44)
  fig=px.bar(shown,x='list_usd_per_lb',y='Offer',color='Type',orientation='h',hover_data=['product_name','weight_basis'],color_discrete_map={'Dizzy Creek':BURG,'Selected peer':BLUE},labels={'list_usd_per_lb':'Price per lb ($)','Offer':''},title=f'Advertised {cut} prices');fig.update_traces(texttemplate='$%{x:.2f}',textposition='inside',textfont_color='white',cliponaxis=False);fig.update_xaxes(range=[0,float(shown.list_usd_per_lb.max())*1.23] if shown.list_usd_per_lb.max()>0 else None);chart(fig,'client_prices','Source: public product listings. Prices vary by pack, grade, fat ratio and delivery.')
  if points.company_id.nunique()<2:st.info('Dizzy Creek prices shown; regional peer prices unavailable.')
  if cut=='ground beef' and s['market']=='United States':
   g=ground_comparison(p)
   if g:st.write(f"**What this suggests:** Dizzy Creek’s ${g['client']:.0f}/lb list price is {abs(g['variance']):.1%} below the ${g['median']:.0f}/lb median of {g['peers']} selected peers.")
   if g:small_note('Benchmark peers: Snake River Farms, KC Cattle Company and Crowd Cow.')
 else:st.info('Price-per-pound comparison unavailable. See advertised pack prices below.')
 coverage=pricing_coverage(t,s['market'],cut)
 directory(coverage,'price_coverage',{'Company':'Company','Price per lb ($)':'Listed price per lb','Price coverage':'Price availability'},'Pricing across all selected competitors',True)
 directory(p,'client_products',{'Company':'Company','product_name':'Product','listed_price_usd':'Advertised pack price (USD)','package_weight_lb':'Stated pack weight (lb)','list_usd_per_lb':'Price per lb (USD)','usd_per_lb_low':'Lowest price from stated weight range','usd_per_lb_high':'Highest price from stated weight range','product_url':'Product page'},'View product details')


def marketing(t,s):
 intro('Marketing priorities','Connect product clarity, useful content and focused customer development to paid orders and repeat purchases.')
 recommendation('Marketing priority','Make the existing offer easier to discover, understand and buy.','Use competitor practices as design ideas. Start with product accuracy and measurement, then test selected content and offers before increasing paid acquisition spending.')
 a,b,c=st.tabs(['Find customers','Help customers buy','Encourage repeat orders'])
 with a:
  action('Brand awareness, search and social','Competitors use ranch or supplier stories, recipes and product education. Dizzy Creek has its own ranch story and range to explain.','Develop useful cut and cooking content, descriptive product titles and linked social posts. Begin with a selected four-week content test.','Relevant search visits, product clicks, qualified enquiries and attributable paid orders.')
  small_note('Source: official company pages and competitor product education.')
  st.markdown('**Resources:** approved product facts and imagery; a content/editor resource; website access and search/analytics reporting.')
  action('Restaurant and wholesale acquisition','Published menus and regional service models identify relevant customer applications.','Prepare a chef-facing product brief, develop a small shortlist and use a costed sample-and-follow-up sequence.','Qualified buyer conversations, sample-to-first-paid orders, second paid orders and contribution after acquisition and delivery costs.')
  st.markdown('**Resources:** commercial development time, product specifications, safe samples and a workable fulfilment arrangement.')
 with b:
  action('Website clarity and product education','The Picanha page contained a filet-mignon reference; chuck naming was inconsistent. Competitor cut guides provide a useful presentation model.','Align names, descriptions and pack information; explain cooking uses; improve button labels and contrast; add a clear trade enquiry route.','Corrected product fields, completed buying-path checks, product-to-cart activity and qualified trade enquiries.')
  st.markdown('**Resources:** product owner, editor and developer time.')
  action('Promotions, bundles and gifting','Dizzy Creek already has cases, mixed bundles and gifting. Crowd Cow organises gifts by recipient or budget; KC Cattle presents mixed beef boxes.','Clarify existing occasions, pack weights and delivery terms. Test one costed existing offer before creating a larger promotion.','Paid orders, credit-adjusted contribution, fulfilment cost and repeat purchase within an agreed window.')
  st.markdown('**Resources:** product photography/copy, current inventory, complete offer costs and customer service capacity.')
 with c:
  action('Consumer retention','Selected competitors offer subscriptions and rewards.','Start with consent-based preparation and replenishment messages linked to an existing product. Defer a full subscription build.','Second paid purchases among eligible customers, net contribution after messaging and incentive costs, and opt-outs.')
  st.markdown('**Resources:** consented customer records, a suitable email tool, content and order reconciliation.')
  action('Trade and host reorders','The proposed sales workflow connects sample follow-ups with venue reordering.','Keep the sample, first-order and reorder conversation distinct. Review customer feedback and service reliability alongside contribution.','First and second paid venue orders, payment timing, refunds and delivered contribution.')
  st.markdown('**Resources:** commercial account ownership, order and payment records, and fulfilment support.')
 st.markdown('### What the proposed marketing partnership would deliver')
 directory(pd.DataFrame([
  {'Work':'Product and website improvement','Deliverable':'Corrected product copy, cut guides and trade enquiry brief','Measure':'Buying-path completion and qualified enquiries'},
  {'Work':'Content and customer acquisition','Deliverable':'Selected content/offer test with a publication and cost log','Measure':'Attributable paid orders and acquisition cost'},
  {'Work':'Restaurant and wholesale development','Deliverable':'Use-led shortlist, sample brief and follow-up review','Measure':'Paid trials, paid reorders and delivered contribution'},
  {'Work':'Secondary cuts and freezer feasibility','Deliverable':'Meal-use propositions, one-host business case and pilot reporting','Measure':'Pounds sold by cut, host sell-through and incremental contribution'},
 ]),'marketing_service',{'Work':'Workstream','Deliverable':'Practical deliverable','Measure':'Commercial measure'},'Delivery and measurement',True)
 small_note('Review progress at 30, 60 and 90 days against the agreed commercial measures.')
 with st.expander('Supporting website test detail'):
  d=website_comparison(t,s['market']);names=d.Company.drop_duplicates().tolist()
  fig=px.scatter(d,x='performance_score',y='Company',color='Company',symbol='Test',color_discrete_map={'Dizzy Creek Craft Beef':BURG,'Snake River Farms':BLUE},labels={'performance_score':'Mobile test score (0–100)','Company':''},title='Website tests varied between runs');fig.update_xaxes(range=[0,100]);fig.update_traces(marker=dict(size=12))
  chart(fig,'website_test_detail','Source: two mobile website tests per company; loading warnings apply.')


def sales(t,s):
 intro('Sales and product opportunities','Lead with a customer use and a workable service model, rather than a longer list of products or prospects.')
 cards([('Everyday meals','Ground beef and patties','A burger or meatball proposition is relevant to eight of the documented restaurant menu applications.'),('Quick cooking','Sirloin tips','Present a clear portion, preparation and pack-use story for suitable quick-cook applications.'),('Slow cooking','Chuck, brisket and short ribs','Use preparation guides and appropriate pack sizes to explain braising, smoking and slow-cook uses.')])
 small_note('Sources: existing product listings and published restaurant menus.')
 a,b,c=st.tabs(['Restaurants','Wholesale & grocery','Regional opportunities'])
 with a:
  from dashboard.analytics.data import region_rows
  d=region_rows(t['p2_restaurant_prospects'],s['market']);d=d[d.qualification_gate=='Source-supported menu fit'];uses=menu_applications(d)
  st.markdown(f'### {len(d)} menu-fit restaurant prospects in this selection')
  if len(uses):
   fig=px.bar(uses,x='Restaurants',y='Menu use',orientation='h',text='Restaurants',color_discrete_sequence=[BLUE],labels={'Menu use':''},title='Where the restaurant menu fit is strongest');fig.update_traces(textposition='inside');chart(fig,'restaurant_application_comparison','Source: published menus. Prospects grouped by primary menu application.')
  st.markdown('**Recommended sales approach:** shortlist relevant kitchens → discuss specifications and delivered pricing → use a costed sample → seek a paid trial → assess repeat ordering.')
  st.write('The proposed follow-up sequence is Day 3 and Day 10 after sampling. A 25 lb trial relates to the aggregate venue order. Measure paid orders and repeat contribution.')
  directory(d,'client_restaurants',{'restaurant_name':'Restaurant','location':'Location','relevant_dish':'Relevant menu dish'},'Explore relevant restaurants',True)
 with b:
  directory(pd.DataFrame([
   {'Route':'Restaurant supply','Buyer':'Kitchen buys product for menu use','Terms':'Proposed: 25 lb aggregate minimum; first 3 orders prepaid, then Net 7; shipping billed separately at cost.','Measure':'Paid reorders and delivered contribution'},
   {'Route':'Freezer-host wholesale','Buyer':'Host buys stock and resells to its own customers','Terms':'Proposed venue terms as above. Host consumer prices and economics are separate.','Measure':'DCC wholesale contribution and host reorders; host sell-through if shared'},
   {'Route':'Grocery / distributor','Buyer':'Reseller purchases under a specific agreement','Terms':'Payment and order terms by agreement. Proposed grocery pricing rules require a consistent policy.','Measure':'Delivered contribution, payment timing and repeat orders'},
   {'Route':'Direct consumer freezer','Buyer':'Consumer buys individual packs from the retail operator','Terms':'Retail payment and operating costs apply; the 25 lb venue minimum does not apply.','Measure':'Paid sell-through, repeat visits and full outlet contribution'},
  ]),'sales_channels',{'Route':'Route to customer','Buyer':'Who buys','Terms':'Commercial model','Measure':'What to measure'},'Keep the routes commercially distinct',True)
  small_note('Proposed sales terms. Grocery pricing: cost + 10% falls below the cost + $2/lb floor when cost is under $20/lb.')
  st.markdown('**Commercial implication:** a wholesale invoice is not the final consumer sale. Include acquisition, delivery, credits, host economics and payment timing before judging the opportunity.')
 with c:
  from dashboard.components.geo import state_map
  r=t['p2_restaurant_prospects'].query('qualification_gate == "Source-supported menu fit"').copy();r['state']=r.location.str.extract(r'\b(NY|NJ)\b',expand=False)
  r=r[r.state.notna()];r=r if s['market']=='United States' else r[r.state==('NY' if s['market']=='New York' else 'NJ')]
  hosts=t['p3a_location_opportunities'];hosts=hosts if s['market']=='United States' else hosts[hosts.state==('NY' if s['market']=='New York' else 'NJ')]
  fig=state_map(r.groupby('state').size().to_dict(),'Restaurant and freezer-host opportunities',secondary_counts=hosts.groupby('state').size().to_dict())
  if fig is not None:chart(fig,'restaurant_region_map','Sources: published restaurant and site locations; US Census boundaries. State totals: menu-fit prospects and screened host examples.',height=440)
  st.markdown('**Recommended approach:** develop a compact customer cluster with a reliable, costed delivery route.')


def freezer(t,s):
 intro('Freezer retail: a staged investment decision','Compare retail formats, operating examples and a staged one-host pilot.')
 recommendation('Recommendation: investigate further','Assess one staffed partner host. Defer a standalone pod.','A host checkout model is the preferred lower-complexity concept to investigate. Proceed to a limited selling pilot only when site responsibilities, complete costs, product supply and safe operation form a workable business case.')
 a,b,c=st.tabs(['Business case & pilot','Equipment & fees','NY/NJ host opportunities'])
 with a:
  directory(pd.DataFrame([
   {'Format':'Partner-hosted branded freezer','How it works':'Host checkout; wholesale purchase or a separate consignment agreement.','Trade-off':'Existing shopper setting and staff; host economics reduce the supplier share.','Decision':'Investigate first'},
   {'Format':'Automated vending machine','How it works':'Customer pays; a mechanism delivers a sealed pack.','Trade-off':'Pack handling, jams, payment and cold-chain response require an operator.','Decision':'Later option after real-pack tests'},
   {'Format':'Smart freezer','How it works':'Customer opens a payment-enabled freezer; AI or RFID identifies the basket.','Trade-off':'Mixed baskets; recurring fees, recognition disputes and vendor dependence.','Decision':'Later option after host/checkout validation'},
   {'Format':'Standalone retail pod','How it works':'A separate enclosure plus retail, freezer and payment systems.','Trade-off':'Site, power, security, cleaning and operating responsibilities increase.','Decision':'Defer capital investment'},
  ]),'freezer_models',{'Format':'Retail format','How it works':'Customer experience','Trade-off':'Commercial trade-off','Decision':'Recommended position'},'Compare the four retail formats',True)
  st.markdown('### Real implementations show both opportunity and operating risk')
  cases=t['p3a_implementation_cases'].set_index('case_id')
  for cid in ['FC303','FC307','FC308']:
   r=cases.loc[cid];st.markdown(f'**{r.operator} — {r.status}.** {r.commercial_lesson}');small_note(f'Source: [{r.operator}]({r.source_url})')
  small_note('Closure causes and machine-level returns are not established for these examples.')
  directory(t['p3a_implementation_cases'],'freezer_cases',{'operator':'Business','location':'Location','channel_model':'Retail model','status':'Reported status','commercial_lesson':'Commercial lesson','source_url':'Source'},'View all implementation examples')
  st.markdown('### Proposed selling pilot: one host, a narrow range, a measured decision')
  cards([('Before launch','A complete one-host business case','Define the supply and host model, installed cash requirement, replenishment route, site permissions and cold-chain responsibilities.'),('Pilot weeks 1–6','Test paid demand and service','Start with at most 3–4 suitable products. Review sell-through, stock availability, restocking cost, refunds and temperature incidents.'),('Pilot weeks 7–12','Review repeat sales and contribution','Compare paid reorders and complete incremental costs. Continue, change or end the test against a defined cash-risk limit.')])
  st.write('**Expansion decision:** add automation or another outlet only after paid sales, repeat ordering, reliable operation and incremental cash contribution justify it. Stop sales when safe temperature history is unknown or required safety controls fail.')
  small_note('Proposed pilot. Site permissions, eligible products and cold-chain controls are launch requirements.')
 with b:
  e=t['p3a_equipment_suppliers'];priced=e[e.hardware_usd.notna()].copy();priced['Equipment label']=priced.model.map(lambda name:'<br>'.join(textwrap.wrap(name,22)))
  fig=px.bar(priced.sort_values('hardware_usd'),x='hardware_usd',y='Equipment label',orientation='h',color_discrete_sequence=[BLUE],labels={'hardware_usd':'Equipment price ($)','Equipment label':''},title='Hardware price is only part of the investment');fig.update_traces(texttemplate='$%{x:,.0f}',textposition='inside');chart(fig,'client_freezer_costs','Source: supplier listings. Hardware only; installation, stock and operating costs excluded. Equipment capabilities differ.')
  st.write('**Business takeaway:** compare total installed and operating costs. Standalone pod pricing requires a complete site quotation.')
  fees=platform_fees(t);fig=px.line(fees,x='Monthly sales used for calculation ($)',y='Published platform charge ($/month)',color='Equipment',color_discrete_sequence=[BLUE,'#425E6E',BURG],labels={'Monthly sales used for calculation ($)':'Monthly sales scenario ($)','Published platform charge ($/month)':'Platform fee ($/month)'},title='Platform charges vary with the supplier model')
  chart(fig,'freezer_fee_comparison_line','Supplier fee rules applied to illustrative sales levels. Platform fees only; processing, tags and operations excluded.')
  directory(e,'client_equipment',{'model':'Equipment','channel_model':'Retail approach','hardware_usd':'Published hardware price ($)','qualification':'Important limitations'},'Compare equipment details')
 with c:
  from dashboard.components.geo import state_map
  h=t['p3a_location_opportunities'];h=h if s['market']=='United States' else h[h.state==('NY' if s['market']=='New York' else 'NJ')]
  fig=state_map(h.groupby('state').size().to_dict(),'NY/NJ locations screened as host examples',unit='screened site examples')
  if fig is not None:chart(fig,'freezer_host_map','Sources: published site information; US Census boundaries. Screened site examples; host interest unconfirmed.',height=440)
  st.write('**Location strategy:** investigate a compact replenishment cluster. Farm markets offer food-shopping context; specialist BBQ or outdoor stores are customer-fit hypotheses with additional food-retail requirements. Some listed farms are direct meat competitors.')
  directory(h,'freezer_hosts',{'site_name':'Site example','state':'State','region':'Area','site_type':'Setting','commercial_gate':'Commercial limitation'},'Review the screened location examples',True)


def financial(t,s):
 intro('Financial planning','Translate a proposed order or outlet into revenue, expenses and contribution before committing resources.')
 a,b=st.tabs(['Order contribution','Investment & break-even'])
 with a:order_planner(t,s)
 with b:investment_planner()

def order_planner(t,s):
 st.write('Enter an order scenario to compare revenue, product cost and contribution.')
 a,b,c=st.columns(3);quantity=a.number_input('Quantity sold (lb)',min_value=0.,value=None,key='simple_quantity');price=b.number_input('Selling price per lb ($)',min_value=0.,value=None,key='simple_price');cost=c.number_input('Product cost per lb ($)',min_value=0.,value=None,key='simple_cost')
 vals=[quantity,price,cost]
 if all(v is not None for v in vals):
  revenue=quantity*price;product_cost=quantity*cost;spread=revenue-product_cost
  metrics([('Sales revenue',f'${revenue:,.2f}'),('Product cost',f'${product_cost:,.2f}'),('Contribution before other costs',f'${spread:,.2f}')])
  small_note('Product contribution before delivery, selling and other operating costs.')
  comparison=order_volume_comparison(quantity,price,cost)
  if not comparison.empty:
   fig=px.line(comparison,x='Quantity sold (lb)',y='Amount ($)',color='Series',color_discrete_map={'Sales revenue':BURG,'Product cost':BLUE},title='Revenue vs product cost')
   chart(fig,'financial_volume_comparison_line','Scenario based on your entries; product costs only.')

 with st.expander('Add delivery and selling costs'):
  delivery=st.number_input('Delivery and handling for this order ($)',min_value=0.,value=None,key='simple_delivery');selling=st.number_input('Payment, marketing and sales costs ($)',min_value=0.,value=None,key='simple_selling');other=st.number_input('Other applicable costs ($)',min_value=0.,value=None,key='simple_other')
  if all(v is not None for v in vals+[delivery,selling,other]):
   net=quantity*(price-cost)-delivery-selling-other;st.metric('Contribution after the costs entered',f'${net:,.2f}');small_note('Scenario contribution after the costs entered.')



def investment_planner():
 from dashboard.financial.client_planning import investment_scenario
 st.write('Enter a monthly scenario for one outlet or sales channel.')
 a,b,c=st.columns(3)
 q=a.number_input('Monthly sales volume (lb)',min_value=0.,value=None,key='investment_q')
 p=b.number_input('Selling price per lb ($)',min_value=0.,value=None,key='investment_price')
 pc=c.number_input('Product cost per lb ($)',min_value=0.,value=None,key='investment_cost')
 a,b,c=st.columns(3)
 v=a.number_input('Other variable costs per lb ($)',min_value=0.,value=None,key='investment_variable',help='Include relevant handling, payment, loss, sales and host costs per sold pound.')
 f=b.number_input('Monthly fixed expenses ($)',min_value=0.,value=None,key='investment_fixed',help='Include relevant rent, platform fees, labour, utilities, insurance and other recurring cash costs.')
 i=c.number_input('Initial cash investment ($)',min_value=0.,value=None,key='investment_initial',help='Include equipment, installation, setup and opening working capital.')
 small_note('Include costs for one operator and sales channel.')
 result=investment_scenario(q,p,pc,v,f,i)
 if result is None:
  st.info('Enter the six figures to calculate contribution, break-even and cash recovery.');return
 metrics([('Monthly revenue',f"${result['revenue']:,.2f}"),('Monthly expenses entered',f"${result['expenses']:,.2f}"),('Monthly profit contribution',f"${result['monthly_contribution']:,.2f}")])
 a,b=st.columns(2)
 if result['break_even_lb'] is not None:a.metric('Monthly break-even volume',f"{result['break_even_lb']:,.1f} lb")
 else:a.info('No positive per-pound contribution. More volume cannot recover fixed expenses under these inputs.')
 if i==0:b.metric('Initial investment to recover','$0')
 elif result['recovery_months'] is not None:b.metric('Indicative cash recovery',f"{result['recovery_months']:,.1f} months")
 else:b.info('The initial investment is not recovered while monthly contribution is zero or negative.')
 fig=px.line(result['cash_curve'],x='Month',y='Unrecovered / recovered cash ($)',color_discrete_sequence=[BURG],title='When this scenario recovers its cash');fig.add_hline(y=0,line_dash='dot',line_color=BLUE);chart(fig,'investment_cash_recovery','Scenario: constant monthly sales and costs over 24 months. Zero marks initial cash recovery.')
 small_note('Simple recovery uses entered costs; tax, financing and changes in working capital are excluded.')

def plan(t,s):
 intro('Business Growth Strategy','A 90-day programme of practical deliverables and measurable commercial tests.')
 recommendation('Implementation direction','Fix buying clarity first. Test focused demand next. Expand only on demonstrated economics.','Marketing and commercial development should support the existing range and a small set of customer opportunities. Use the same paid-order and complete-cost measures to decide which activities to continue.')
 windows=growth_windows(t).copy();windows['Stage']=windows['Stage'].replace({'Improve product information':'Product clarity','Test marketing and sales':'Sales tests','Review results and refine':'Results review'})
 fig=px.bar(windows,x='Window length',y='Stage',base=windows['Start day']-1,orientation='h',color_discrete_sequence=[BLUE],hover_data={'Period':True,'Window length':False,'Start day':False},labels={'Window length':'Programme day','Stage':''},title='Sequence the work before increasing investment');fig.update_xaxes(range=[0,90],tickvals=[0,30,60,90]);fig.update_yaxes(autorange='reversed');chart(fig,'growth_sequence_comparison','Proposed 90-day implementation sequence.',height=300)
 cards([('Days 1–30','Establish the offer and baseline','Deliver corrected product details, clearer buying paths, a narrow restaurant shortlist and a usable cost/measurement baseline.'),('Days 31–60','Run selected commercial tests','Deliver a practical content/offer test and, where feasible, a costed restaurant sample-and-follow-up sequence. Assess one hosted-freezer business case.'),('Days 61–90','Decide what earns further resources','Review first and repeat paid orders, acquisition and delivery costs, contribution and service reliability. Keep, adjust or stop the tests.')])
 st.markdown('### Marketing and Commercial Development')
 directory(pd.DataFrame([
  {'Role':'Marketing / commercial partner','Contribution':'Product and campaign briefs; useful content; prospect research; sample follow-up coordination; compact commercial reporting.','Resources':'Selected scope, access, editorial/design capacity and costed activity budget.'},
  {'Role':'Business management / product team','Contribution':'Product facts, supply decisions, commercial pricing, spending and investment decisions.','Resources':'Inventory, product costs, order/payment records and operational capacity.'},
  {'Role':'Developer / fulfilment / local host','Contribution':'Website changes, delivery, checkout, stock control and safety responsibilities as relevant to the selected test.','Resources':'A defined operator and service arrangement.'},
 ]),'plan_roles',{'Role':'Responsible business role','Contribution':'Practical contribution','Resources':'Resources needed'},'Responsibilities and resources',True)
 st.markdown('### Strategic Decisions and Next Steps')
 st.write('Choose the first product/customer proposition and allocate a defined test budget and delivery capacity. Review the initial work at Day 30; compare paid orders, repeat behaviour and complete contribution at Days 60 and 90. Treat freezer investment as a separate decision after the one-host business case.')
 small_note('The separate 12-week freezer selling pilot begins after site and operating preparation.')

