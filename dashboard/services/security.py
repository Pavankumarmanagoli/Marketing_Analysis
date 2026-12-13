"""Access modes for the public client export and optional restricted hosting."""
import json,os
from pathlib import Path

PUBLIC_TABLES={'company_dimension','market_membership','p2_company_metrics','p2_product_catalog','p2_restaurant_prospects','p2_distribution_network','p2_website_measurements','p3a_equipment_suppliers','p3a_implementation_cases','p3a_location_opportunities','growth_roadmap','evidence_index'}

def authorized(email,allowed):return bool(email) and email.lower() in {x.strip().lower() for x in allowed if x.strip()}

def is_public_export(path=None):
 try:
  path=path or Path(__file__).resolve().parents[2]/'data/dashboard/dashboard_snapshot.json'
  snapshot=json.loads(Path(path).read_text())
  return snapshot.get('edition')=='Client-facing application export' and set(snapshot.get('tables',{}))==PUBLIC_TABLES
 except (OSError,ValueError,TypeError):return False

def enforce(st):
 mode=os.getenv('DCC_AUTH_MODE','public')
 if mode=='public':
  if not is_public_export():st.error('The hosted app requires the public client data export.');st.stop()
  return
 if mode=='local':
  if st.get_option('server.address') not in ['127.0.0.1','localhost','::1']:
   st.error('Local mode requires a localhost address.');st.stop()
  return
 if mode!='oidc':st.error('Unknown authentication mode; access denied.');st.stop()
 allowed=os.getenv('DCC_ALLOWED_EMAILS','').split(',')
 if not any(x.strip() for x in allowed):st.error('Access denied: authorized-user allowlist is not configured.');st.stop()
 if not st.user.is_logged_in:
  st.info('Sign in to access the dashboard.')
  if st.button('Sign in'):st.login()
  st.stop()
 if not authorized(st.user.get('email'),allowed) or st.user.get('email_verified') is not True:
  st.error('Access denied: a verified, authorized email address is required.');st.stop()
 if st.sidebar.button('Sign out'):st.logout()
