"""Presentation helpers; no business data or performance estimates are created here."""
import html
import streamlit as st

def recommendation(label,title,body):
 st.markdown(f'<section class="recommendation"><div class="eyebrow">{html.escape(label)}</div><h2>{html.escape(title)}</h2><p>{html.escape(body)}</p></section>',unsafe_allow_html=True)

def cards(items):
 cols=st.columns(len(items))
 for col,item in zip(cols,items):
  label,title,body=item
  with col:st.markdown(f'<section class="business-card"><div class="card-label">{html.escape(label)}</div><h3>{html.escape(title)}</h3><p>{html.escape(body)}</p></section>',unsafe_allow_html=True)

def action(finding,meaning,work,measure):
 st.markdown(f'**{finding}**\n\n{meaning}\n\n**Recommended action:** {work}\n\n**Measure:** {measure}')
