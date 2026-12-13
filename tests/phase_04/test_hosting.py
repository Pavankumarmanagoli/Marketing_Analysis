import json
from dashboard.services.security import is_public_export,authorized

def test_export_can_be_hosted():assert is_public_export()

def test_internal_or_unknown_snapshot_is_not_public(tmp_path):
 p=tmp_path/'snapshot.json';p.write_text(json.dumps({'tables':{}}));assert not is_public_export(p)
 p.write_text(json.dumps({'edition':'Client-facing application export','tables':{'p3a_stakeholder_guidance':[]}}));assert not is_public_export(p)
 p.write_text('broken');assert not is_public_export(p)
 assert not is_public_export(tmp_path/'absent.json')

def test_restricted_allowlist_is_case_insensitive_and_not_substring_based():
 assert authorized('OWNER@EXAMPLE.COM',['owner@example.com'])
 assert not authorized('owner@example.com.attacker.invalid',['owner@example.com'])
 assert not authorized('',[])
