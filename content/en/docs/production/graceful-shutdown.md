---
title: Shutdown and service lifecycle
description: Stop admission, wait for active work and handle incomplete Rix shutdown.
route: /docs/production/graceful-shutdown/
version: 0.1.0
---
# Shutdown and service lifecycle

Call `App::stop(wait_ms)` from an application control thread while `run` or `run_https` is serving on another thread. Stop requests close admission and coordinate pending work, active handlers and connections. The call waits up to `wait_ms` and returns a `vix::Result<void>`; the serving call returns its own `vix::Result<ServerStats>` when execution ends. Inspect both outcomes before releasing resources used by handlers.

The `App::stop` path requests cancellation immediately. It does not expose a pre-cancellation grace period. The `wait_ms` argument limits how long this call waits for completion; it does not postpone cancellation or impose a deadline on arbitrary handler code. A failed `stop` with `shutdown_incomplete` means retirement is still waiting for accepted handlers, so application resources must remain alive while the serving call finishes.

The current server can request cancellation and retire connections. A deadline does not guarantee that every in-flight request completes, nor can it kill arbitrary blocking application code. An incomplete shutdown is reported by the Rix `shutdown_incomplete` error identity. A successful stop does not clean up databases, background work or other application-owned resources for you.

Arrange signal handling so a safe application thread calls `stop`; avoid complex operations inside an asynchronous signal handler. Stop accepting new work at any upstream proxy or service manager as appropriate, then allow an application-specific drain period. Account for persistent connections and clients that disconnect during the transition. See [server lifecycle](/docs/framework/server-lifecycle/) and [concurrency](/docs/architecture/concurrency/).

For exact declarations, see [`rix::App::stop`](/docs/reference/router/app/#stop-f09888be) and [`rix::ServerLifecycle`](/docs/reference/server/serverlifecycle/).
