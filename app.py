from pathlib import Path
import streamlit as st
from dashboard.analytics.data import load_snapshot
from dashboard.services.security import enforce
from dashboard.registry import PAGES,GUIDE
st.set_page_config(page_title='Dizzy Creek Craft Beef — Growth Intelligence',page_icon='◼',layout='wide',initial_sidebar_state='auto')
enforce(st)
st.markdown('<style>'+Path('dashboard/theme/style.css').read_text()+'</style>',unsafe_allow_html=True)
@st.cache_data(show_spinner=False)
def research():return load_snapshot()
try:snapshot,t=research()
except Exception:
 st.error('The information could not be loaded. Please contact the project owner.');st.stop()
st.sidebar.markdown('### DIZZY CREEK\nMarket & Growth Intelligence')
from dashboard.filters.shared import shared
scope=shared(t)
guided=st.sidebar.toggle('Presentation mode',key='guided')
if guided:
 idx=min(st.session_state.setdefault('guide_step',0),len(GUIDE)-1);st.sidebar.caption(f'{idx+1} of {len(GUIDE)}')
 prev,nxt=st.sidebar.columns(2)
 if prev.button('Previous',disabled=idx==0):st.session_state.guide_step=idx-1;st.rerun()
 if nxt.button('Next',disabled=idx==len(GUIDE)-1):st.session_state.guide_step=idx+1;st.rerun()
 slug,_=GUIDE[idx]
else:
 aliases={'national':'competitors','regional':'competitors','website':'marketing','social':'marketing','restaurants':'sales','wholesale':'sales','secondary':'sales','roadmap':'plan','evidence':'executive'}
 options=[p[1] for p in PAGES];slug0=aliases.get(st.query_params.get('page','executive'),st.query_params.get('page','executive'));index=next((i for i,p in enumerate(PAGES) if p[0]==slug0),0)
 name=st.sidebar.radio('Report sections',options,index=index,key='nav_page');slug=PAGES[options.index(name)][0]
st.query_params['page']=slug
st.markdown('<div class="report-header"><span class="eyebrow">Dizzy Creek Craft Beef</span><span class="report-date">Market & Growth Intelligence</span></div>',unsafe_allow_html=True)
next(p[2] for p in PAGES if p[0]==slug)(t,scope)
st.caption('Dizzy Creek Craft Beef · Market & Growth Intelligence')
