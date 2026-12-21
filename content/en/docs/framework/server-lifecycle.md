---
title: Server lifecycle
description: Start, stop and retire a Rix HTTP or HTTPS application.
route: /docs/framework/server-lifecycle/
version: 0.1.0
---
# Server lifecycle

Construct `rix::App`, register routes and middleware, then call `run(port)` or `run_https(port, tls)`. Serving blocks the calling thread until the server exits and returns `vix::Result<rix::ServerStats>`. The port supplied to `run` overrides the stored configuration port for that call. Use `local_endpoint()` after the listener is active when a dynamically assigned address is needed.

`stop(wait_ms)` can be called from another thread. It requests cancellation immediately and waits up to the supplied duration, returning `vix::Result<void>`. A successful stop result means shutdown completed according to the server operation; a timeout or failed result must be handled. The stop request closes admission and coordinates retirement of connections and pending work. Arbitrary blocking user code cannot be forcibly interrupted by a deadline. The initial interface does not make repeated `run` calls on the same application a supported restart pattern.

Keep `App`, handler captures and resources needed by active callbacks alive until serving and shutdown finish. Do not modify routes or middleware while serving. A signal handler should not call complex C++ server operations directly; arrange a safe application control path that invokes `stop`. See [shutdown](/docs/production/graceful-shutdown/) and [concurrency](/docs/architecture/concurrency/).

For exact declarations, see [`rix::App`](/docs/reference/router/app/) and [`rix::ServerLifecycle`](/docs/reference/server/serverlifecycle/).
