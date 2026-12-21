---
title: Observability
description: Use Rix server statistics and completion callbacks while supplying application diagnostics.
route: /docs/production/observability/
version: 0.1.0
---
# Observability

`App::run` and `run_https` return `ServerStats` when serving ends. The counters include accepted, completed, failed and cancelled connections, request counts, accept and handler rejections, resource-limit rejections, deadline expirations, active and peak connections, running and pending handlers, pending TLS handshakes and logical reservation totals. `Response::on_complete` can notify application code after one response transfer succeeds.

The exposed counter names are `accepted`, `completed`, `failed`, `cancelled`, `requests_received`, `requests_completed`, `accept_failures`, `handler_rejections`, `resource_limit_rejections`, `deadline_expirations`, `active`, `peak_active`, `pending_tls_handshakes`, `pending_handlers`, `running_handlers`, `reserved_message_bytes` and `peak_reserved_message_bytes`. `lifecycle` reports the server lifecycle state, and `last_error` may hold a Vix error. A returned aggregate cannot replace per-request diagnostics; application logs should add route and correlation context where needed without recording sensitive inputs.

These values are useful diagnostics, not a complete tracing or metrics subsystem. A completion callback is absent on interrupted transfer and does not prove the remote application processed a response. Keep callback work short and protect shared counters used by concurrent callbacks.

An application should provide its own structured logs, request correlation, metrics, tracing, health endpoints and alerting if operations require them. Avoid logging secrets, credentials or full untrusted bodies by default. Distinguish application failures from HTTP, network and TLS errors. See [error handling](/docs/framework/error-handling/) and [resource limits](/docs/production/resource-limits/).

For exact declarations, see [`rix::ServerStats`](/docs/reference/server/serverstats/).
