---
title: Framework architecture
description: Understand the boundaries between application code, Rix, Vix and the operating system.
route: /docs/architecture/overview/
version: 0.1.0
---
# Framework architecture

An application defines routes, handlers, middleware, data policy and operational configuration. Rix supplies the web-facing `App`, `Request`, `Response`, `Validation` and server coordination interfaces. Vix supplies the underlying HTTP, Network, TLS, Concurrency, Files, cancellation, results and error identities. The operating system supplies sockets, files, scheduling and process resources.

```text
Application handlers and policy
          ↓
Rix routing, request/response adaptation, server coordination
          ↓
Vix HTTP, Network, TLS, Concurrency, Files and Standard
          ↓
Operating system
```

This is a responsibility diagram, not a claim that every request follows one fixed execution path. Rix's `Json` is an alias of its JSON dependency. Rix does not own Vix's transport protocol, cryptographic algorithms or general-purpose concurrency contracts. Consult [Vix documentation](https://www.vixcpp.com/docs/) for those interfaces.

Rix 0.1.0 also contains lower-level server types. This guide describes the approved `App` path, which is the starting point for Framework applications. The [execution model](/docs/architecture/execution-model/) describes the current implementation; it is not a permanent scheduling specification.

For exact declarations, see [API reference](/docs/reference/) and [release behavior](/docs/specifications/).
