import streamlit as st
GLOBAL_FILTERS=['Market']
def shared(t):
 with st.sidebar:
  market=st.selectbox('Market',['United States','New York','New Jersey'],key='client_market')
 return {'market':market}
