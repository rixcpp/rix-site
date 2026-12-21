---
title: Connection lifecycle
description: Trace admission, keep-alive, failure and retirement of HTTP and HTTPS connections.
route: /docs/architecture/connection-lifecycle/
version: 0.1.0
---
# Connection lifecycle

The Vix listener accepts a transport connection. Rix checks active-connection and logical reservation capacity before admitting work. For HTTPS, the admitted connection proceeds through a Vix TLS handshake. HTTP parsing then creates a request exchange. Transfer success, protocol failure, deadline expiry, cancellation or client disconnect determines whether the connection can continue.

`keep_alive` is disabled by default, so one exchange is the normal initial behavior. When enabled, `max_requests_per_connection` and `idle_timeout_ms` bound reuse between exchanges. A persistent connection still occupies active connection capacity. Unread request body data may need to be drained before reuse; failure can retire the connection.

The server stops admitting new connections during shutdown, requests cancellation where needed and retires connections as work ends. A client disconnect or TLS failure may prevent any HTTP response. Rix counters distinguish accepted, completed, failed and cancelled work, but the underlying socket and TLS mechanisms belong to Vix. See [execution model](/docs/architecture/execution-model/) and [persistent connection limits](/docs/production/resource-limits/).

For exact declarations, see [`rix::ServerStats`](/docs/reference/server/serverstats/).
