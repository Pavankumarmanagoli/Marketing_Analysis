import io,re,json
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from openpyxl import Workbook
from dashboard.analytics.data import record_class
BURG='#792F42';SLATE='#243746';BLUE='#7896A5'
def safe_cell(x):return "'"+x if isinstance(x,str) and x.lstrip().startswith(('=','+','-','@')) else x

def csv_bytes(df):return df.map(safe_cell).to_csv(index=False).encode('utf-8-sig')
def excel_bytes(df):
 w=Workbook();sh=w.active;sh.title='Filtered research';sh.append(list(df.columns))
 for row in df.itertuples(index=False,name=None):sh.append([safe_cell(None if pd.isna(x) else str(x) if isinstance(x,(dict,list)) else x) for x in row])
 sh.freeze_panes='A2';sh.auto_filter.ref=sh.dimensions
 from openpyxl.styles import Font,PatternFill,Alignment
 for c in sh[1]:c.font=Font(color='FFFFFF',bold=True);c.fill=PatternFill('solid',fgColor='243746')
 for col in sh.columns:sh.column_dimensions[col[0].column_letter].width=min(65,max(14,len(str(col[0].value))+2))
 b=io.BytesIO();w.save(b);return b.getvalue()

def title(name,insight,action):
 st.subheader(name);st.markdown(insight);st.markdown(f'**Recommended next step:** {action}')

def note(text):st.caption(text)
def cards(items):
 for col,(label,value) in zip(st.columns(len(items)),items):col.metric(label,value)

def table(df,key,columns=None):
 if columns:df=df[[c for c in columns if c in df]]
 search=st.text_input('Search this table',key=key+'_search',placeholder='Search any displayed field')
 if search:df=df[df.astype(str).apply(lambda c:c.str.contains(search,case=False,regex=False)).any(axis=1)]
 if df.empty:st.info('No records match these filters. Reset or broaden the scope; missing evidence is not a zero or an absent capability.');return df
 with st.expander('Table sort and export',expanded=False):
  sort=st.selectbox('Sort column',list(df.columns),key=key+'_sort');desc=st.checkbox('Descending',key=key+'_desc');df=df.sort_values(sort,ascending=not desc,na_position='last',key=lambda s:s.astype(str) if s.dtype=='object' else s)
  c1,c2=st.columns(2);c1.download_button('Download filtered CSV',csv_bytes(df),key+'.csv','text/csv',key=key+'_csv');c2.download_button('Download filtered Excel',excel_bytes(df),key+'.xlsx','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',key=key+'_xlsx')
  st.caption('Exports contain the current filtered/search/sorted records. Empty cells remain unknown; formula-like strings are escaped.')
 # Native dataframe supports column sorting, keyboard navigation and source links.
 cfg={c:st.column_config.LinkColumn(c.replace('_',' ').title()) for c in df if c.endswith('_url') and df[c].fillna('').astype(str).str.startswith(('https://','http://')).any()}
 display=df.copy()
 for col in display:
  if display[col].isna().any():display[col]=display[col].map(lambda v:'Not available' if pd.isna(v) else v).astype(str)
 st.dataframe(display,width='stretch',height=min(440,70+len(df)*35),hide_index=True,column_config=cfg)
 st.caption(f'{len(df):,} records in this view. Column headers sort; information is shown only where available.')
 return df

def plot(fig,key,source,implication,selection=None):
 fig.update_layout(font=dict(family='Arial',size=13,color=SLATE),paper_bgcolor='white',plot_bgcolor='white',margin=dict(l=12,r=22,t=68,b=42),height=380,legend=dict(orientation='h',y=-.22),title=dict(font=dict(size=17),x=0),colorway=[BURG,BLUE,'#425E6E','#B5C4CD'],hoverlabel=dict(bgcolor='white'))
 fig.update_xaxes(showgrid=True,gridcolor='#EDF0F3',zeroline=False);fig.update_yaxes(showgrid=False,zeroline=False)
 args=dict(key=key,width='stretch',config={'displaylogo':False,'toImageButtonOptions':{'format':'png','filename':key,'scale':2}})
 if selection:args.update(on_select='rerun',selection_mode='points')
 st.session_state.setdefault('rendered_chart_ids',set()).add(key)
 event=st.plotly_chart(fig,**args);st.caption(source);st.markdown('**Commercial implication:** '+implication)
 if selection and event and event.selection.points:
  vals=[p.get('customdata',[None])[0] for p in event.selection.points if p.get('customdata')];selection(vals)
 return event

def bar(df,x,y,title,color=None):
 fig=px.bar(df,x=x,y=y,orientation='h',color=color,title=title,color_discrete_map={'Reference company':BURG,'Competitor':BLUE});fig.update_xaxes(rangemode='tozero');fig.update_layout(yaxis={'categoryorder':'total ascending'});return fig

def matrix(df,rows,cols,value,title):
 pivot=df.pivot_table(index=rows,columns=cols,values=value,aggfunc='max',dropna=False);return go.Figure(go.Heatmap(z=pivot.fillna(-1).values,x=pivot.columns,y=pivot.index,zmin=-1,zmax=1,colorscale=[[0,'#E5E9ED'],[.49,'#E5E9ED'],[.5,'#A7BBC5'],[1,BURG]],showscale=False,hovertemplate='%{y}<br>%{x}<br>Value: %{z}<extra></extra>')).update_layout(title=title,height=max(340,len(pivot)*27+120))

def inspect_evidence(t,ids=None,key='sources'):
 # Retained only as a compatibility hook for internal analytical modules.
 # Source records remain preserved; no inspection UI is rendered for clients.
 return None
