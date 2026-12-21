---
title: Resource ownership
description: Identify borrowed request data, owned responses, callback captures and server lifetime requirements.
route: /docs/architecture/resource-ownership/
version: 0.1.0
---
# Resource ownership

`App` owns route registrations and adapted callable objects. A captured pointer or reference remains borrowed: keep its target alive until serving and callbacks finish. Complete registration before `run` or `run_https`. Destroy the application only after the serving call and shutdown have completed.

| Object or value | Ownership and lifetime |
| --- | --- |
| `Request` | Borrows Vix HTTP request, route parameters and optional stream exchange; use during its call. |
| `Request::body`, `param`, `query`, `header` | Return borrowed views; copy before retaining. |
| `Validation` | Borrows `Request`; owns its parsed JSON and diagnostic strings. |
| `Response` text or JSON | Owns the prepared bytes after construction. |
| `Response::file` | Stores a path; the file is opened later and must remain available. |
| Streaming read buffer | Owned by the caller; valid through the read call. |
| `Next` | One synchronous continuation call; do not retain. |
| Completion callback | Stored with the response; captured references must remain valid until it runs or the response is abandoned. |

The server owns connection and transfer state while serving. Vix owns provider, HTTP, TLS and file primitives underneath. The logical reservation counter does not own or cap every process allocation. Application caches, database clients, captured objects and work started by handlers are outside the Framework's memory accounting. See [memory behavior](/docs/production/resource-limits/#memory-behavior) and [shutdown](/docs/production/graceful-shutdown/).

For exact declarations, see [`rix::Request`](/docs/reference/request/request/) and [`rix::Response`](/docs/reference/response/response/).
