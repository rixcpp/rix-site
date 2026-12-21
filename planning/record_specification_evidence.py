"""Maintain candidate identifiers without publishing an unapproved norm."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
text=(root/'planning/RIX_SPECIFICATION_INVENTORY.md').read_text()
rows=[]
for line in text.splitlines():
    if not line.startswith('| ') or line.startswith('| ---') or line.startswith('| Candidate'):
        continue
    cols=[c.strip() for c in line.strip('|').split('|')]
    if len(cols)!=5:continue
    title,interfaces,evidence,open_decision,ready=cols
    rows.append({'contract_id':f'RIX-SPEC-{len(rows)+1:03d}',
                 'candidate_statement':title,
                 'applicable_package':'rixcpp/rix 0.1.0',
                 'affected_interfaces':interfaces,
                 'source_and_test_evidence':evidence,
                 'unresolved_decisions_and_qualification':open_decision,
                 'platform_scope':'Linux x86-64 with GCC 13.3.0 and Vix 3.0.2 for selected local checks only',
                 'approval_status':'not approved',
                 'public_disposition':'release-scoped behavior only; no normative specification'})
assert len(rows)==14,len(rows)
(root/'planning/rix-specification-evidence.json').write_text(json.dumps({'schema_version':1,'package':'rixcpp/rix','version':'0.1.0','approved_normative_count':0,'candidates':rows},indent=2)+'\n')
print('Recorded',len(rows),'unapproved candidates')
