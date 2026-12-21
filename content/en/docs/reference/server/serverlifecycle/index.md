---
title: rix::ServerLifecycle
description: Enumeration reported by `ServerStats::lifecycle` for the concurrent server lifecycle.
route: /docs/reference/server/serverlifecycle/
version: 0.1.0
---
# rix::ServerLifecycle

Enumeration reported by `ServerStats::lifecycle` for the concurrent server lifecycle. It distinguishes ready, running, admission-closed, draining, cancellation and terminal states.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L999)

These values expose current lifecycle observation. They do not imply that every application sees every intermediate state or that a handler is forcibly interrupted at a transition.

## Public interface

The enumerators below form the public declaration in this release.

```cpp
enum class ServerLifecycle
{
    Ready,
    Running,
    AdmissionClosed,
    Draining,
    CancellationRequested,
    Retiring,
    Stopped,
    IncompleteShutdown
};
```

## Example

After obtaining a server statistics snapshot:

```cpp
if (stats.lifecycle == rix::ServerLifecycle::IncompleteShutdown)
{
    // Accepted work has not finished retiring.
}
```

## Members

### `Ready` {#ready}

```cpp
Ready
```

Server initialized but not serving.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1006)

### `Running` {#running}

```cpp
Running
```

The server's request-processing loop is active.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1011)

### `AdmissionClosed` {#admissionclosed}

```cpp
AdmissionClosed
```

New connection admission has been stopped.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1018)

### `Draining` {#draining}

```cpp
Draining
```

The server is allowing accepted work to drain.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1025)

### `CancellationRequested` {#cancellationrequested}

```cpp
CancellationRequested
```

Cooperative cancellation has been requested.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1032)

### `Retiring` {#retiring}

```cpp
Retiring
```

The server is retiring execution resources.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1039)

### `Stopped` {#stopped}

```cpp
Stopped
```

The server's serving lifecycle has finished.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1047)

### `IncompleteShutdown` {#incompleteshutdown}

```cpp
IncompleteShutdown
```

Shutdown has not completed within the wait period.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1054)

## Related

- [Usage and behavior](/docs/production/graceful-shutdown/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
