import json, pathlib, hashlib
r=pathlib.Path(__file__).parents[1]
c=json.loads((r/'contract/live_claims.json').read_text())
s=json.loads((r/'AUTONOMOUS_STATE.json').read_text())
assert c['orid']=='NjbMkeaOKD' and len(c['claims'])==5
assert s['claim_1_outcome']['verdict']=='toy'
assert s['publication_allowed'] is False
for line in (r/'evidence/source/SHA256SUMS').read_text().splitlines():
 h,n=line.split('  '); assert hashlib.sha256((r/'evidence/source'/n).read_bytes()).hexdigest()==h
