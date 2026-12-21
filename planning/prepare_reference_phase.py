"""Prepare unpublished per-identity documentation dispositions and checklist."""
from pathlib import Path
import hashlib
import json
import re

root=Path(__file__).resolve().parents[1]
source=json.loads((root/'planning/rix-public-api.json').read_text())
entities=source['entities']
assert len(entities)==333

def slug(text):
    return re.sub(r'[^a-z0-9]+','-',text.lower()).strip('-')

rows=[]
for e in entities:
    status=e['documentation_status']
    if status=='internal_only':
        disposition='internal_excluded'
        route=None
        anchor=None
    elif e['name']=='rix::Json':
        disposition='external_alias_reference'
        route=e['reference_route']
        anchor=e['member_anchor']
    elif status=='deferred_pending_status_and_qualification':
        disposition='published_outside_initial_scope'
        route='/docs/reference/availability/'
        anchor='api-'+hashlib.sha256(e['key'].encode()).hexdigest()[:12]
    else:
        disposition='baseline_reference_only' if status=='planned_reference_only' else 'initial_reference'
        route=e['reference_route']
        anchor=e['member_anchor']
        if e['kind']=='constant' and e['header']=='include/rix/Server.hpp':
            route='/docs/reference/server/errors/'
            anchor=slug(e['name'].split('::')[-1])
    rows.append({
        'key':e['key'], 'name':e['name'], 'kind':e['kind'],
        'header':e['header'], 'declaration':e['declaration'],
        'initial_scope':e['initial_scope'], 'support_classification':e['support_classification'],
        'disposition':disposition, 'route':route,'anchor':anchor,
        'source_url':e['evidence'][0] if e['evidence'] else None,
        'example_required':e['example_required'],
        'review_status':'pending',
    })

assert len(set(x['key'] for x in rows))==333
assert len(set((x['route'],x['anchor']) for x in rows if x['route'] and x['anchor']))==len([x for x in rows if x['route'] and x['anchor']])
(root/'planning/rix-reference-disposition.json').write_text(json.dumps({
    'schema_version':1,'package':'rixcpp/rix','version':'0.1.0',
    'artifact_digest':source['artifact_digest'],'entities':rows,
},indent=2)+'\n')

checklist=root/'planning/RIX_DOCUMENTATION_CHECKLIST.md'
text=checklist.read_text()
marker='## Complete API reference and remaining documentation phase'
if marker not in text:
    phase='''\n\n'''+marker+'''\n\nA checkmark on an identity means its exact declaration, classification, destination and applicable public reference were reviewed. For excluded identities, it means the exclusion and availability record were verified; it does not promote that interface into the approved guide perimeter. Normative candidates require separate owner approval.\n\n### Preparation\n\n'''
    phase+='\n'.join('- [ ] '+x for x in [
        'Read engineering records, 333-identity inventory, current guides and editorial standards.',
        'Verify published package, source revision, Registry pin and qualification perimeter.',
        'Resolve declaration and status discrepancies before public reference publication.',
        'Establish isolated consumer and focused local validation fixtures.'])+'\n\n'
    phase+='### API reference pages\n\n'
    routes=sorted(set(x['route'] for x in rows if x['route'] and x['route']!='/docs/reference/'))
    phase+='\n'.join(f'- [ ] `{route}`: declaration synopsis, per-identity anchors, behavior, ownership, errors, example where meaningful, source and related links.' for route in routes)+'\n\n'
    phase+='### Individual identity dispositions\n\n'
    for x in rows:
        phase+=f"- [ ] `{x['key']}`: {x['disposition']} → {x['route'] or 'internal only'}{('#'+x['anchor']) if x['anchor'] else ''}.\n"
    phase+='\n### Current-version behavior and specification candidates\n\n'
    phase+='\n'.join('- [ ] '+x for x in [
        'Publish a specification-status index without unapproved normative commitments.',
        'Application, routing, request, response, middleware, execution, concurrency, resource, error, streaming, lifecycle and HTTP/TLS boundaries.',
        'Map every proposed normative statement to source, tests, limits, platforms and owner approval in unpublished records.',
        'Validate status, cross-references and absence of unpublished draft pages.'])+'\n\n'
    phase+='### Compatibility and qualification\n\n'
    phase+='\n'.join('- [ ] '+x for x in [
        'Version and source dependency model; exact Vix CLI selection.',
        'Source and ABI compatibility position; deprecation and migration policy.',
        'Platform, compiler, Vix SDK, dependency and runtime qualification.',
        'Security qualification and concrete limitations; unsupported capabilities.'])+'\n\n'
    phase+='### Vix Registry case study\n\n'
    phase+='\n'.join('- [ ] '+x for x in [
        'Inspect public Registry source, manifest, lockfile and safe deployment evidence.',
        'Separate Rix, Vix and Registry-specific application responsibilities.',
        'Publish case study and restrained homepage reference.',
        'Verify links, feature claims and deployment provenance boundary.'])+'\n\n'
    phase+='### Final validation\n\n'
    phase+='\n'.join('- [ ] '+x for x in [
        'Coverage validator accounts for all 333 identities and exact supported declarations/anchors.',
        'Review every public reference page and compile/execute applicable examples.',
        'Check specification, compatibility, security and case-study claims.',
        'Update guide links, navigation, search, sitemap and localization fingerprints.',
        'Pass build, checks, external links, browser and git diff --check.',
        'Complete unpublished numerical engineering report.'])+'\n'
    checklist.write_text(text+phase)
print('Prepared',len(rows),'identity dispositions')
