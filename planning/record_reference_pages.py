"""Produce a reviewable page map for the current reference phase."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
loc=json.loads((root/'planning/rix-reference-localization.json').read_text())['pages']
rows=json.loads((root/'planning/rix-reference-disposition.json').read_text())['entities']
lines=['# Rix Framework reference phase page inventory','',
'Unpublished. All routes below apply to the published `rixcpp/rix` 0.1.0 artifact. Source fingerprints and reserved French counterparts are in `rix-reference-localization.json`. The reference coverage gate validates per-identity destinations, declarations and generated anchors.','',
'| Route | Role | Identity count | Example |', '| --- | --- | ---: | --- |']
for p in loc:
 route=p['route'];text=(root/p['source']).read_text()
 if route=='/docs/reference/availability/':role='Availability only; no qualified usage'
 elif route=='/docs/reference/':role='Reference navigation and headers'
 elif route.startswith('/docs/reference/'):role='Identity and member reference'
 elif route.startswith('/docs/specifications/'):role='Version-scoped behavior; zero approved norms'
 elif route.startswith('/docs/compatibility/'):role='Compatibility or qualification boundary'
 else:role='Public source case study'
 lines.append(f'| `{route}` | {role} | {len(p["api_identity_keys"])} | {"Focused C++ fragment" if "```cpp" in text else "No executable example"} |')
lines+=['','## Review record','',
'- Exact public declarations and overloads come from the published-header inventory; the 22 identity pages were reviewed for status, section structure, examples and source destinations. The `rix::ServerLifecycle` enum synopsis and alias anchors were corrected during review.','- Selected long pages and configuration structures were inspected in rendered screenshots at desktop and mobile widths. The automated browser audit covered every route in both themes; it cannot substitute for future per-interface behavioral qualification.','- The 144-item availability record establishes publication only. Two implementation identities have no public route.','- No French translation was published. Every new English page has a fingerprint and a reserved `/fr/` equivalent.','']
(root/'planning/RIX_REFERENCE_PAGE_INVENTORY.md').write_text('\n'.join(lines))
print('Recorded',len(loc),'pages')
