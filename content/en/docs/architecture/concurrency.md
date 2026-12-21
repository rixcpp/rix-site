---
title: Concurrency and synchronization
description: Understand concurrent callbacks, shared handler state and blocking operations.
route: /docs/architecture/concurrency/
version: 0.1.0
---
# Concurrency and synchronization

`handler_workers` sets the fixed worker count for handler execution. Separate requests can invoke the same route handler or middleware concurrently. Rix stores callable objects, so mutable captures shared across calls need application synchronization. Request-local state is for one exchange; it is not a shared-state synchronization mechanism.

| Operation | Boundary |
| --- | --- |
| Register routes or middleware | Complete before serving; concurrent mutation is unsupported. |
| Handle separate requests | May run concurrently on workers. |
| Use one `Request`, `Response`, `Validation` or `Next` | No general concurrent-use guarantee. |
| Call `App::stop` | Can be invoked from another thread while serving; do not destroy the app until serving returns. |
| Block in user code | Occupies a worker; a deadline cannot forcibly stop arbitrary C++ code. |

The lower-level sequential server interface is thread-affine; do not infer that its rules apply to `App` or that `App` makes every object thread-safe. The Vix Network provider and execution resource coordinate their own state, but application objects and captured state remain the application's responsibility. A mutex in an implementation is not a general public thread-safety promise.

Callbacks that capture a reference must not outlive that reference. A response completion callback can run after its handler returns, so captures must survive transfer or own the needed data. Prefer bounded work and explicit cancellation checks in long operations. See [ownership](/docs/architecture/resource-ownership/) and [timeouts](/docs/production/timeouts/).

For exact declarations, see [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/) and [`rix::ConcurrentHandler`](/docs/reference/server/concurrenthandler/).
