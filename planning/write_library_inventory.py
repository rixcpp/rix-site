"""Render the human-readable companion to the per-identity JSON inventories."""
from pathlib import Path
from collections import Counter
import json

root=Path(__file__).resolve().parents[1]
observations={
 "pdf": """## Technical findings

- Canonical facade: §<rix/pdf.hpp>§, namespace §rix::pdf§. The separate §<rix/pdf/pdf.hpp>§ header declares a global legacy §pdf§ namespace and is not included by the facade.
- §Document§ owns pages in a vector. Adding pages can invalidate page references. §Page§ stores borrowed pointers to placed §Image§ objects; images need stable addresses through serialization.
- The writer emits PDF 1.4. §write§ copies the document and materializes a complete output string. §save§ writes that string through a standard file stream and is not an atomic-replacement interface.
- §PdfResult<T>§, §PdfStatus§ and §PdfError§ belong to this library, not Vix Standard. Allocation and other standard exceptions are not covered by a universal no-throw contract.
- The installed headers and tests match the local commit named above byte-for-byte for the inspected public surface. Registry metadata does not attest that Git revision as the publication source.
- The local §v0.1.0§ tag points to a different commit than the content-equivalent revision. Do not infer package bytes from the tag.

## Reference disposition

Canonical §rix::pdf§ identities have precise reference destinations. Lower-level §rix::pdf::writer§ declarations are labeled as such. Global §pdf§ declarations are compatibility interfaces and are not part of the canonical facade. Private and §detail§ identities remain inventoried but are excluded from public API navigation. The machine inventory records each declaration, overload, source line, classification, route and anchor.
""",
 "csv": """## Technical findings

- The single installed header is §<rix/csv.hpp>§, namespace §rix::csv§. §Row§ and §Table§ are owning standard vectors. §RowView§ borrows rows; §DictReader§ can borrow or own a table.
- The published package is 0.1.0, but the installed header's version macros and §version()§ report 2.0.0. Local tags §v0.1.0§, §v0.2.0§, §v0.3.0§ and §v0.3.1§ do not resolve the package/header discrepancy.
- The parser processes bytes. Full-table parsing retains all rows; §StreamingParser§ retains current field and row storage. Default field and row-width limits are zero (unbounded at the library level).
- §DictReader§ owning mode has implicit copy and move operations that do not rebind its internal pointer. Do not copy or move an owning reader in this version.
- §DictWriter::flush_to§ clears its buffer after §ostream::write§ even if the stream records failure without throwing. The application must check stream state and retain retry data separately when needed.
- Field-size validation precedes §field_transformer§. Transformations can enlarge a field beyond the configured limit and can change whether a row is considered empty or a comment.
- The installed header matches the local commit named above byte-for-byte. Registry metadata does not attest that Git revision as the publication source.

## Reference disposition

Public §rix::csv§ declarations have reference destinations and member anchors. §detail§ and private members remain inventoried but are excluded from supported API navigation. §rows()§ exposes an implementation-namespaced return type; its documented use is through the public range-returning function rather than independent promises about that type. Deprecated §load_csv§ and §save_csv§ remain recorded and labeled.
"""
}
for lib in ("pdf","csv"):
    data=json.loads((root/"planning"/("rix-"+lib+"-public-api.json")).read_text())
    entities=data["entities"]
    kinds=Counter(e["kind"] for e in entities)
    disposition=Counter(e["documentation_disposition"] for e in entities)
    md="# "+lib.upper()+" public API inventory\n\nUnpublished. Inventory of explicitly declared identities in the installed §rixcpp/"+lib+"§ 0.1.0 public headers. Implicit C++ special members are described by language rules, not counted as explicit declarations. Repeated namespace openings and forward declarations are normalized.\n\n"
    md+="## Artifact identity\n\n- Package: §"+data["package"]+"@0.1.0§\n- Artifact digest: §"+data["artifact_digest"]+"§\n- Content-equivalent local Git revision: §"+data["content_equivalent_git_revision"]+"§\n- Published Git commit attestation: unavailable in the checked Registry catalog metadata.\n- Machine inventory: [§rix-"+lib+"-public-api.json§](rix-"+lib+"-public-api.json).\n\n"
    md+="## Coverage\n\n- Headers: "+str(len(data["headers"]))+"\n- Explicit identities: "+str(len(entities))+"\n\n| Disposition | Identities |\n| --- | ---: |\n"
    for label,n in sorted(disposition.items()):md+="| "+label.replace("_"," ")+" | "+str(n)+" |\n"
    md+="\n| Kind | Identities |\n| --- | ---: |\n"
    for label,n in sorted(kinds.items()):md+="| "+label.replace("_"," ")+" | "+str(n)+" |\n"
    md+="\n## Installed public headers\n\n"
    md+="\n".join("- §"+h.removeprefix("include/")+"§" for h in data["headers"])+"\n\n"
    md+="## Canonical top-level declarations\n\n| Identity | Kind | Reference |\n| --- | --- | --- |\n"
    top=[]
    for e in entities:
        if e["disposition"]!="public" or not e["reference_route"] or e["kind"]=="namespace":continue
        name=e["name"]
        if len(name.split("::"))!=3:continue
        if e["kind"] not in ("class","struct","class_template","enum","alias","concept","function","function_template","macro","variable"):continue
        if (name,e["kind"]) in top:continue
        top.append((name,e["kind"]))
        md+="| §"+name+"§ | "+e["kind"]+" | §"+e["reference_route"]+"#"+e["member_anchor"]+"§ |\n"
    md+="\n"+observations[lib]
    (root/"planning"/("RIX_"+lib.upper()+"_PUBLIC_API_INVENTORY.md")).write_text(md.replace("§",chr(96)))
    print(lib,len(entities),dict(disposition))
