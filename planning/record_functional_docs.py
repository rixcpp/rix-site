"""Refresh unpublished English/French route and page review inventories."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[1]
content = root / 'content' / 'en'
navigation = (root / 'scripts' / 'docs-navigation.mjs').read_text()
entries = re.findall(r"\['([^']+)', '(/docs/[^']*)'\]", navigation)
files = {}
for path in content.rglob('*.md'):
    source = path.read_text()
    match = re.search(r'^route: (\S+)$', source, re.M)
    if match:
        files[match.group(1)] = (path, source)

sections = ['Start', 'Framework', 'Architecture', 'Production', 'Security']
records = []
section = 'Start'
for label, route in entries:
    if route == '/docs/reference/':
        break
    if route.startswith('/docs/framework/'):
        section = 'Framework'
    elif route.startswith('/docs/architecture/'):
        section = 'Architecture'
    elif route.startswith('/docs/production/'):
        section = 'Production'
    elif route.startswith('/docs/security/'):
        section = 'Security'
    if route not in files:
        raise SystemExit(f'Missing source: {route}')
    path, source = files[route]
    version = re.search(r'^version: (\S+)$', source, re.M)
    if not version or version.group(1) != '0.1.0':
        raise SystemExit(f'Missing version: {route}')
    body = source.split('---\n', 2)[2]
    records.append({
        'route': route,
        'section': section,
        'title': label,
        'source': str(path.relative_to(root)),
        'version': version.group(1),
        'source_sha256': hashlib.sha256(body.encode()).hexdigest(),
        'fr_route': '/fr' + route,
        'fr_status': 'not translated',
        'technical_source': {
            'Start': 'Published package manifest; Vix CLI and isolated consumer',
            'Framework': 'Registry-pin public headers; App.cpp; AppTransfer.cpp',
            'Architecture': 'Registry-pin server and transfer implementation; Vix boundaries',
            'Production': 'Registry-pin ServerConfig.cpp; ConcurrentInternal.hpp; Vix HTTP limits',
            'Security': 'Registry-pin request, response and TLS integration; Vix TLS options',
        }[section],
        'checks': ['source and version review', 'internal links and anchors', 'SEO and sitemap', 'light and dark accessibility'],
    })
if len(records) != 34:
    raise SystemExit(f'Unexpected count: {len(records)}')
(root / 'planning' / 'rix-documentation-localization.json').write_text(json.dumps({
    'framework_package': 'rixcpp/rix',
    'version': '0.1.0',
    'source_language': 'en',
    'pages': records,
}, indent=2) + '\n')
lines = [
    '# Initial Framework functional page inventory', '',
    'Unpublished. English pages apply to the approved application subset of `rixcpp/rix` 0.1.0. The published package contains additional interfaces outside this guide. All French equivalents are reserved but unpublished; the source fingerprint in `rix-documentation-localization.json` tracks translation freshness.', '',
    '| Section | Page | Route | Technical evidence | Example |',
    '| --- | --- | --- | --- | --- |',
]
example_routes = {'/docs/first-application/': 'Complete program: built, served, curl checked',
                  '/docs/framework/streaming/': 'Fragment: compiled in consumer harness; stream runtime probe',
                  '/docs/production/configuration/': 'Complete program: built, served, curl checked',
                  '/docs/security/https/': 'Fragment: compiled; disposable certificate HTTPS probe'}
for r in records:
    example = example_routes.get(r['route'], 'Code fragments checked where present' if '```cpp' in files[r['route']][1] else 'No executable code')
    lines.append(f"| {r['section']} | {r['title']} | `{r['route']}` | {r['technical_source']} | {example} |")
lines += ['', '## Review boundaries', '',
    '- The page source, route, fingerprint, French counterpart and scoped evidence are recorded per page in `rix-documentation-localization.json`.',
    '- `npm run check` validates generated links, cross-page anchors, metadata, heading count, sitemap and absence of planning paths. Browser checks cover all generated pages in both themes and representative section pages at desktop, tablet and mobile widths.',
    '- The pages explain observed 0.1.0 and Registry-pin behavior. No normative specification or source/ABI compatibility commitment was approved in this phase.',
    '- The 0.1.0 API reference and availability record now provide identity destinations. Owner-approved normative specifications, complete French translations and qualification of post-pin features remain separate work.', '']
(root / 'planning' / 'RIX_FUNCTIONAL_PAGE_INVENTORY.md').write_text('\n'.join(lines))
print(f'Recorded {len(records)} pages')
