from pathlib import Path
import json
import plotly.graph_objects as go

def state_map(counts,title,unit="selected prospects",secondary_counts=None):
 p=Path(__file__).resolve().parents[2]/'data/dashboard/state_boundaries.geojson'
 if not p.exists():return None
 geo=json.loads(p.read_text());fig=go.Figure();all_x=[];all_y=[]
 for f in geo['features']:
  prop=f['properties'];state=prop['STUSAB'];n=int(counts.get(state,0));geom=f['geometry'];polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
  for i,poly in enumerate(polys):
   ring=poly[0];all_x.extend(x[0] for x in ring);all_y.extend(x[1] for x in ring);fig.add_trace(go.Scatter(x=[x[0] for x in ring],y=[x[1] for x in ring],mode='lines',fill='toself',fillcolor='#E8D7DD' if n else '#EDF0F3',line=dict(color='#7896A5',width=1),hovertemplate=f'{prop["NAME"]}: {n} {unit}<br>State aggregate; no venue coordinates<extra></extra>',showlegend=False))
  label=f'{state}: {n}' if secondary_counts is None else f'<b>{state}</b><br>{n} restaurant prospects<br>{int(secondary_counts.get(state,0))} host examples'
  hover=f'{prop["NAME"]}: {n} {unit}' if secondary_counts is None else label
  fig.add_trace(go.Scatter(x=[float(prop['INTPTLON'])],y=[float(prop['INTPTLAT'])],mode='markers+text',marker=dict(size=12,color='#792F42'),text=[label],textfont=dict(size=11),textposition='top center',name=state,hovertemplate=hover+'<extra></extra>',showlegend=False))
 fig.update_layout(title=title,xaxis=dict(visible=False,range=[min(all_x)-.35,max(all_x)+.35],rangemode='normal',constrain='domain'),yaxis=dict(visible=False,range=[min(all_y)-.35,max(all_y)+.35],scaleanchor='x',scaleratio=1.3),dragmode='pan');return fig
