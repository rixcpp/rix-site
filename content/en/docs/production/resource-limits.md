---
title: Resource limits and overload
description: Understand where Rix connection, handler, body and logical memory limits apply.
route: /docs/production/resource-limits/
version: 0.1.0
---
# Resource limits and overload

Rix applies different limits at different stages. `max_active_connections` bounds admitted connections and includes TLS handshakes. `handler_workers` bounds running handler work, and `pending_handlers` bounds additional queued handler work. Vix HTTP `limits` bound parsed and serialized messages; streaming totals and chunks have separate Rix limits. Listener `backlog` requests an OS queue size and does not guarantee how a saturated listener behaves.

| Capacity reached | Possible consequence |
| --- | --- |
| Connection admission or logical reservation | New connection is rejected or closed before a handler runs. |
| Handler workers and pending slots | Work cannot be admitted; `handler_rejections` may increase. |
| HTTP message or body ceiling | Parsing or transfer fails; an HTTP response is not guaranteed. |
| Stream total or chunk ceiling | Stream operation returns an error or the transfer ends. |
| Deadline | Operation can fail and connection may be retired. |

Do not assume every rejected exchange receives 429, 503 or another HTTP status. A local oversized buffered request at the default 64 KiB body ceiling ended with a connection reset. Clients that transmit slowly can occupy connection and deadline capacity; long blocking handlers occupy workers. Size limits do not replace admission policy, upstream limits or application backpressure.

## Memory behavior {#memory-behavior}

The server allocates provider, listener, worker and connection state. Each buffered request can retain a body up to its HTTP ceiling; JSON parsing, queued work, response text, file transfer buffers and application code can allocate additional memory. Streamed requests avoid a single whole-body Rix buffer, but transport and application buffers still exist.

`max_reserved_message_bytes` accounts for a logical reservation based on decoded request and serialized response ceilings for admitted connections. `ServerStats::reserved_message_bytes` and `peak_reserved_message_bytes` report that reservation, not allocated bytes or resident memory. They do not cap JSON objects, handler captures, the OS, Vix provider allocations or application dependencies. Measure memory for your own workload and concurrency levels before choosing process limits.

For the concurrent server's ordinary message reservation, one connection reserves the configured `total_decoded_message_bytes` plus `serialized_message_bytes`. With an explicit nonzero budget, admission capacity is at most the budget divided by that per-connection reservation and at most `max_active_connections`. The application uses a streaming exchange path whose reservation also accounts for bounded stream chunks, so the exact admission capacity can be lower. This is accounting for capacity decisions, not an allocation of that many bytes and not an upper bound on process RSS.

## Overload {#overload}

When workers are occupied, pending capacity can delay a handler; once it is full, admission may reject work. Active connections can also be occupied by persistent clients, TLS handshakes or slow transfers. A disconnected client can fail a read or write after application work began. Design handlers so expensive work has its own concurrency and cancellation policy, and make side effects safe to retry when clients cannot tell whether a request completed. See [execution model](/docs/architecture/execution-model/) and [observability](/docs/production/observability/).

For exact declarations, see [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/) and [`rix::ServerStats`](/docs/reference/server/serverstats/).
