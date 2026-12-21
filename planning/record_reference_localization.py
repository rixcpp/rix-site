"""Record fingerprints and reserved French routes for new technical pages."""
from pathlib import Path
import hashlib,json,re
root=Path(__file__).resolve().parents[1]
source=root/'content/en'
old=json.loads((root/'planning/rix-documentation-localization.json').read_text())
oldroutes={i['route'] for i in old['pages']}
new=[]
for path in source.rglob('*.md'):
    text=path.read_text()
    route=re.search(r'^route: (\S+)$',text,re.M)
    if not route or route.group(1) in oldroutes:continue
    route=route.group(1)
    if not (route.startswith(('/docs/reference/','/docs/specifications/','/docs/compatibility/')) or route=='/engineering/vix-registry/'):continue
    if route=='/docs/reference/':pass
    body=text.split('---\n',2)[2]
    new.append({'route':route,'source':str(path.relative_to(root)),'version':'0.1.0','source_sha256':hashlib.sha256(body.encode()).hexdigest(),'fr_route':'/fr'+route,'fr_status':'not translated','heading_ids':re.findall(r'\{#([a-z0-9-]+)\}',body),'api_identity_keys':[]})
rows=json.loads((root/'planning/rix-reference-disposition.json').read_text())['entities']
for record in new:
    record['api_identity_keys']=[i['key'] for i in rows if i['route']==record['route']]
new.sort(key=lambda x:x['route'])
(root/'planning/rix-reference-localization.json').write_text(json.dumps({'schema_version':1,'source_language':'en','pages':new},indent=2)+'\n')
print('Recorded',len(new),'pages')
