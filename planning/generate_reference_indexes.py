"""Build public reference navigation from the reviewed disposition map."""
from pathlib import Path
from collections import defaultdict
import json
root=Path(__file__).resolve().parents[1]
items=json.loads((root/'planning/rix-reference-disposition.json').read_text())['entities']
source=json.loads((root/'planning/rix-public-api.json').read_text())['entities']
head=sorted({i['header'] for i in source}|{'include/rix/rix.hpp'})
REV='1bdfcd296de4cbade9a6a00d97ecece04c374ce6'
page=root/'content/en/reference.md'
page.write_text('''---
title: Rix Framework API reference
description: Public interfaces distributed with Rix Framework 0.1.0, with version and qualification boundaries.
route: /docs/reference/
version: 0.1.0
---
# Rix Framework API reference

This reference covers the application interfaces in the published `rixcpp/rix` 0.1.0 package. It also identifies lower-level server interfaces that are available in the package but are not directly used by the Vix Registry application. Availability is not a cross-version compatibility commitment.

The [availability record](/docs/reference/availability/) lists published additions outside the initial Framework guide perimeter. The [compatibility pages](/docs/compatibility/) explain the evidence and limits of qualification.

## Namespace {#namespace-rix}

The Rix-owned interfaces below are in namespace `rix`. [Namespace declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L24). The `rix::Json` alias names an externally provided nlohmann JSON value type. Types under `vix` belong to Vix; see [Vix documentation](https://www.vixcpp.com/docs/).

## Application interfaces

- [`rix::App`](/docs/reference/router/app/): routes, middleware, HTTP and HTTPS execution.
- [`rix::Request`](/docs/reference/request/request/): request data and streaming access.
- [`rix::Response`](/docs/reference/response/response/): status, headers, bodies, files and completion callback.
- [`rix::Response::FileBody`](/docs/reference/response/filebody/): planned file transfer.
- [`rix::Middleware`](/docs/reference/router/middleware/) and [`rix::Next`](/docs/reference/router/next/): synchronous middleware composition.
- [`rix::Validation`](/docs/reference/validation/validation/): request checks and failure response.
- [`rix::Json`](/docs/reference/json/json/) and [`rix::json`](/docs/reference/json/functions/): JSON value alias and construction functions.

## Configuration and server state

- [`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/): listener, request and execution limits.
- [`rix::ServerStats`](/docs/reference/server/serverstats/) and [`rix::ServerLifecycle`](/docs/reference/server/serverlifecycle/): serving observations.
- [Rix server error identities](/docs/reference/server/errors/): six Rix-owned identities carried by Vix results.

## Lower-level server interfaces

These interfaces are published and referenceable. Direct Registry application use has not been established.

- [`rix::HttpServer`](/docs/reference/server/httpserver/) and [`rix::HttpsServer`](/docs/reference/httpsserver/httpsserver/): sequential serving.
- [`rix::HttpConcurrentServer`](/docs/reference/server/httpconcurrentserver/) and [`rix::HttpsConcurrentServer`](/docs/reference/httpsserver/httpsconcurrentserver/): concurrent serving.
- [`rix::Handler`](/docs/reference/server/handler/) and [`rix::ConcurrentHandler`](/docs/reference/server/concurrenthandler/): Vix HTTP handler signatures.
- [`rix::StreamExchange`](/docs/reference/stream/streamexchange/) and [`rix::StreamingHandler`](/docs/reference/stream/streaminghandler/): lower-level streaming.

## Headers

The published package has these 15 public headers. Including a header does not make every reachable declaration part of the initial application guide perimeter.

| Header | Published source |
| --- | --- |
'''+''.join(f'| `<{h.removeprefix("include/")}>` | [Declaration](https://github.com/rixcpp/rix/blob/{REV}/{h}) |\n' for h in head)+'''
## Related

- [Current-release behavior and specification status](/docs/specifications/)
- [Version and compatibility](/docs/compatibility/)
- [Known limitations](/docs/compatibility/limitations/)
''')
other=[i for i in items if i['disposition']=='published_outside_initial_scope']
groups=defaultdict(list)
for i in other:groups[i['header']].append(i)
intro='''---
title: Published interfaces outside the initial guide perimeter
description: Rix Framework 0.1.0 interfaces available in the package without initial qualification.
route: /docs/reference/availability/
version: 0.1.0
---
# Published interfaces outside the initial guide perimeter

These names occur in the published `rixcpp/rix` 0.1.0 headers. They were introduced after the approved Registry consumer baseline or have not been qualified for the initial application guides. This record establishes availability only. It does not provide usage instructions, a support promise, or a statement that the interface is absent.

Multipart and Server-Sent Events are explicitly marked experimental in their public headers. The other entries below are outside the initial guide perimeter; they are not automatically classified as experimental. Consult the linked declarations when evaluating them, and pin the package revision for such use.

The [initial reference](/docs/reference/) covers the approved application subset and separately labels lower-level interfaces.
'''
for header,entries in sorted(groups.items()):
    intro+=f'\n## `<{header.removeprefix("include/")}>`\n\n'
    for i in entries:
        label=i['name'].replace('`','')
        intro+=f'- <span id="{i["anchor"]}"></span>`{label}` ({i["kind"]}). [Published declaration]({i["source_url"]}).\n'
p=root/'content/en/docs/reference/availability.md'
p.write_text(intro)
print(len(head),'headers and',len(other),'availability identities')
