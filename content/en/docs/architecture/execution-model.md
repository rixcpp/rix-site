---
title: Execution model
description: Follow listener admission, handler scheduling, transfer and retirement in Rix 0.1.0.
route: /docs/architecture/execution-model/
version: 0.1.0
---
# Execution model

`App::run` and `run_https` construct a concurrent server, bind a Vix Network listener and enter a blocking serve operation. Rix admits connections up to `max_active_connections`. HTTPS admission includes TLS handshakes. A bounded Vix execution resource runs handlers using `handler_workers` workers with `pending_handlers` additional work slots. The accept and transfer paths coordinate with the Network provider; no separate application scheduler is exposed.

The application path receives a request head before submitting exchange work to a worker. The worker then runs the Rix adapter. For a normal route, the adapter reads the body under the configured buffered-body ceiling before dispatching middleware and the route handler. For `stream_post`, it gives the handler a stream exchange so the handler can read chunks. Both paths ultimately transfer through Vix HTTP and Network. This distinction matters when a large or slow body occupies a worker.

```text
Vix listener → Rix admission → Vix HTTP request head → bounded worker submission
                    │                                      ↓
                    └── capacity checks            Rix body read and dispatch
                                                           ↓
                                                 Vix HTTP response transfer
                                                           ↓
                                                reuse or retire connection
```

The handler is synchronous while it runs on a worker. A blocking handler or slow body read occupies worker capacity; other admitted work may wait in the bounded queue. A connection can be active while a handler waits or while transfer proceeds. Connection capacity and handler capacity therefore measure different things. The response completion callback runs on the transfer path after successful completion, not as an independently scheduled background task.

When capacity or a deadline prevents progress, work can be rejected or the connection can end without an application-generated response. The exact outcome depends on the stage of failure. `ServerStats` exposes counters, but it is not a full trace of every operation. See [resource limits](/docs/production/resource-limits/), [overload](/docs/production/resource-limits/#overload) and [shutdown](/docs/production/graceful-shutdown/).

For exact declarations, see [`rix::HttpServer`](/docs/reference/server/httpserver/) and [`rix::HttpConcurrentServer`](/docs/reference/server/httpconcurrentserver/).
