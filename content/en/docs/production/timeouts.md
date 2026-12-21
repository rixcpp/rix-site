---
title: Timeouts and deadlines
description: Distinguish Rix exchange deadlines, persistent idle time and application work duration.
route: /docs/production/timeouts/
version: 0.1.0
---
# Timeouts and deadlines

`operation_timeout_ms` defaults to 5000 ms and applies to the server's exchange operations. `idle_timeout_ms` defaults to 5000 ms and applies between exchanges when `keep_alive` is enabled. Both accept 1–30000 ms. `stop(wait_ms)` has a separate wait duration for shutdown coordination. Vix Network and HTTP enforce underlying operation deadlines and cancellation; Rix passes the configured policy into those operations.

A deadline can interrupt a network read, write or handshake. It cannot forcibly unwind arbitrary blocking C++ handler code, a database call or a lock wait. Handler duration is therefore not bounded solely by `operation_timeout_ms`. Use dependency-specific timeouts, cancellation and bounded workloads in application code.

The first exchange uses a deadline established when the connection is admitted. On a persistent connection, the next request head has an idle deadline between exchanges and an operation deadline for its processing. These limits can expire at different stages. A pending handler can also be cancelled before it starts; cancellation after user code starts requires that code or its dependencies cooperate.

The configured limit is not a promise that a client will receive a timeout status: a connection may close before headers can be sent. Persistent idle time is between requests, not an overall connection lifetime. `max_requests_per_connection` provides an independent reuse count. See [connection lifecycle](/docs/architecture/connection-lifecycle/) and [shutdown](/docs/production/graceful-shutdown/).

For exact declarations, see [`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/).
