import os,hmac
from urllib.parse import urlparse

def authorized(email,allowed):return bool(email) and email.lower() in {x.strip().lower() for x in allowed if x.strip()}
def enforce(st):
 mode=os.getenv('DCC_AUTH_MODE','local');address=st.get_option('server.address')
 if mode=='local':
  if address not in ['127.0.0.1','localhost','::1']:
   st.error('Remote access is disabled. Configure OIDC and an explicit authorized-email allowlist before remote use.');st.stop()
  return
 if mode!='oidc':st.error('Unknown authentication mode; access denied.');st.stop()
 allowed=os.getenv('DCC_ALLOWED_EMAILS','').split(',')
 if not any(x.strip() for x in allowed):st.error('Access denied: authorized-user allowlist is not configured.');st.stop()
 if not st.user.is_logged_in:
  st.info('Sign in with the approved identity provider to access the private intelligence platform.')
  if st.button('Sign in'):st.login()
  st.stop()
 if not authorized(st.user.get('email'),allowed) or st.user.get('email_verified') is not True:
  st.error('Access denied: a verified, authorized email address is required.');st.stop()
 if st.sidebar.button('Sign out'):st.logout()
