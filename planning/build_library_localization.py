"""Record future French equivalents without publishing unfinished translations."""
from pathlib import Path
from collections import defaultdict
import hashlib
import json
import re

root=Path(__file__).resolve().parents[1]
records=[]
for lib in ("pdf","csv"):
    inventory=json.loads((root/"planning"/("rix-"+lib+"-public-api.json")).read_text())
    by_route=defaultdict(list)
    for e in inventory["entities"]:
        if e["reference_route"]:
            by_route[e["reference_route"]].append(e["key"])
    sources=[root/"content/en"/(lib+"-docs.md"),root/"content/en"/(lib+"-reference.md")]
    sources+=sorted((root/"content/en/libraries"/lib).rglob("*.md"))
    for path in sources:
        source=path.read_text()
        match=re.match(r"---\n([\s\S]*?)\n---\n",source)
        if not match:raise RuntimeError(path)
        route=re.search(r"(?m)^route: (.+)$",match.group(1)).group(1)
        if not (route.startswith("/libraries/"+lib+"/docs/") or route.startswith("/libraries/"+lib+"/reference/")):continue
        body=source[match.end():]
        anchors=re.findall(r"\{#([a-z0-9-]+)\}",body)
        if not anchors or len(anchors)!=len(set(anchors)):
            raise RuntimeError(f"Missing or duplicated explicit anchors: {path}")
        headings=len(re.findall(r"(?m)^#{1,6} ",body))
        if headings!=len(anchors):
            raise RuntimeError(f"Some headings lack stable anchors: {path} ({headings} headings, {len(anchors)} anchors)")
        records.append({
            "library":lib,"en_route":route,"future_fr_route":"/fr"+route,
            "source":str(path.relative_to(root)),
            "source_sha256":hashlib.sha256(body.encode()).hexdigest(),
            "heading_anchors":anchors,
            "api_identity_keys":by_route.get(route,[]),
            "translation_status":"pending"
        })
records.sort(key=lambda x:x["en_route"])
(root/"planning/rix-library-documentation-localization.json").write_text(json.dumps({"schema_version":1,"records":records},indent=2)+"\n")
print("Library localization records:",len(records))
