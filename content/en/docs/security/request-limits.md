---
title: Request limits and resource protection
description: Apply Rix and Vix request ceilings without assuming comprehensive denial-of-service protection.
route: /docs/security/request-limits/
version: 0.1.0
---
# Request limits and resource protection

Configure Vix HTTP `limits` for start lines, headers, body bytes, trailers and total messages. Rix adds `max_active_connections`, handler and pending-work limits, streamed request and response totals, chunk size and persistent-connection controls. These bounds protect different stages and should be chosen together. An oversized or interrupted request may end with a transport failure rather than an HTTP error response.

Limit downstream work too. A small request can trigger expensive database queries, large JSON expansion, file access or slow external calls. Application code should enforce operation-specific quotas, cancellation and bounded data structures. If a reverse proxy is present, configure its own limits and timeouts without assuming they supersede the application's limits.

The logical message reservation is not a hard process memory limit. Connection and body ceilings alone do not guarantee protection from every denial-of-service condition. Measure behavior under controlled local workloads and monitor rejections, deadlines and process resources. See [configuration](/docs/production/configuration/), [resource limits](/docs/production/resource-limits/) and [timeouts](/docs/production/timeouts/).

For exact declarations, see [`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/).
