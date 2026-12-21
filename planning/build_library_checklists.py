"""Write unpublished, per-page and per-identity documentation completion records."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TASKS = {
    "pdf": [
        "Published artifact, digest, source comparison, manifest, export and dependencies verified",
        "All installed headers inspected and public identities classified",
        "Independent installation and first document compiled and executed",
        "Pages, coordinates, text, drawing, tables, JPEG, metadata and output documented",
        "Error, ownership, memory, security, limits and compatibility boundaries documented",
        "Generated PDF inspected by pdfinfo, pdftotext and pdftoppm",
        "Exact declarations, source links, examples and member destinations validated",
        "Navigation, search, sitemap, metadata and localization records validated",
        "Matching local revision tests and exact-artifact consumer probes passed",
        "Desktop, tablet, mobile, light, dark, copying and accessibility checked",
        "Production build, site checks, external links, source coverage and diff check passed",
    ],
    "csv": [
        "Published artifact, digest, source comparison, manifest, export and dependencies verified",
        "Installed header inspected and public identities classified",
        "Independent installation, parser and writer compiled and executed",
        "Model, parsing, writing, streams, callbacks, views, dictionaries and transforms documented",
        "Dialect, encoding, error, ownership, memory, security and compatibility boundaries documented",
        "CSV quoting, line endings, limits, EOF, malformed input and byte boundaries probed",
        "Exact declarations, source links, examples and member destinations validated",
        "Navigation, search, sitemap, metadata and localization records validated",
        "Matching local revision tests and exact-artifact consumer probes passed",
        "Desktop, tablet, mobile, light, dark, copying and accessibility checked",
        "Production build, site checks, external links, source coverage and diff check passed",
    ],
}

DEFERRED = {
    "pdf": [
        "Resolve the difference between the v0.1.0 tag and artifact-equivalent source revision with publisher evidence",
        "Qualify additional platforms, compilers, PDF viewers and JPEG variants before broad claims",
        "Adopt an explicit source or binary compatibility policy before making cross-version promises",
    ],
    "csv": [
        "Reconcile Registry package 0.1.0 with the header-reported 2.0.0 in a future library release",
        "Resolve the v0.1.0 tag and artifact-equivalent revision with publisher evidence",
        "Fix owning DictReader move and DictWriter failed-stream behavior in a separate library task",
        "Qualify additional platforms and CSV dialects before broad claims",
        "Adopt an explicit source or binary compatibility policy before making cross-version promises",
    ],
}

for library in ("pdf", "csv"):
    data = json.loads((ROOT / "planning" / f"rix-{library}-public-api.json").read_text())
    guide_root = ROOT / "content" / "en" / "libraries" / library / "docs"
    reference_root = ROOT / "content" / "en" / "libraries" / library / "reference"
    guides = sorted(guide_root.rglob("index.md"))
    references = sorted(reference_root.rglob("index.md"))
    lines = [
        f"# {library.upper()} documentation checklist",
        "",
        "Unpublished. Checked entries record completed documentation and the local validation described in the companion evidence record. They do not establish a cross-version compatibility or platform guarantee.",
        "",
        "## Implementation and validation",
        "",
    ]
    lines.extend(f"- [x] {task}." for task in TASKS[library])
    lines.extend(["", "## Guide pages", ""])
    lines.append(f"- [x] `/libraries/{library}/`: independent library entry, package metadata and links.")
    lines.append(f"- [x] `/libraries/{library}/docs/`: documentation landing and navigation.")
    for path in guides:
        route = f"/libraries/{library}/docs/{path.parent.relative_to(guide_root).as_posix()}/"
        lines.append(f"- [x] `{route}`: content, links, version boundary and rendering.")
    lines.extend(["", "## Reference pages", ""])
    lines.append(f"- [x] `/libraries/{library}/reference/`: complete published identity index.")
    for path in references:
        route = f"/libraries/{library}/reference/{path.parent.relative_to(reference_root).as_posix()}/"
        lines.append(f"- [x] `{route}`: declarations, anchors, source links and applicable example.")
    lines.extend(["", "## Published-header identity dispositions", ""])
    lines.append("A checked identity is mapped to a published reference destination or explicitly excluded from the supported API reference. It does not mean the identity is stable or fully qualified.")
    lines.append("")
    for entity in data["entities"]:
        destination = entity["reference_route"]
        if destination:
            destination += "#" + entity["member_anchor"]
        else:
            destination = "excluded from public reference"
        lines.append(
            f"- [x] `{entity['key']}`: {entity['documentation_disposition']} → {destination}."
        )
    lines.extend(["", "## Separate future engineering and qualification work", ""])
    lines.extend(f"- [ ] {task}." for task in DEFERRED[library])
    lines.append("")
    (ROOT / "planning" / f"RIX_{library.upper()}_DOCUMENTATION_CHECKLIST.md").write_text("\n".join(lines))
    print(library, len(guides), "guides", len(references), "reference pages", len(data["entities"]), "identities")
