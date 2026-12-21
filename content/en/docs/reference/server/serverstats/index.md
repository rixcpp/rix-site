---
title: rix::ServerStats
description: Snapshot of concurrent server lifecycle, connection and handler counters.
route: /docs/reference/server/serverstats/
version: 0.1.0
---
# rix::ServerStats

Snapshot of concurrent server lifecycle, connection and handler counters. `App::run` returns it when serving ends; lower-level concurrent servers expose `stats()` while active.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1106)

`reserved_message_bytes` and `peak_reserved_message_bytes` report logical capacity reservations, not allocated memory or RSS. Counters reflect the server implementation at the snapshot point and do not replace request-level logs or metrics.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
struct ServerStats
{
public:
    ServerLifecycle lifecycle{ServerLifecycle::Ready};

    std::uint64_t accepted{};

    std::uint64_t completed{};

    std::uint64_t failed{};

    std::uint64_t cancelled{};

    std::uint64_t requests_received{};

    std::uint64_t requests_completed{};

    std::uint64_t accept_failures{};

    std::uint64_t handler_rejections{};

    std::uint64_t resource_limit_rejections{};

    std::uint64_t deadline_expirations{};

    std::size_t active{};

    std::size_t peak_active{};

    std::size_t pending_tls_handshakes{};

    std::size_t pending_handlers{};

    std::size_t running_handlers{};

    std::size_t reserved_message_bytes{};

    std::size_t peak_reserved_message_bytes{};

    std::optional<vix::Error> last_error{};

};
```

## Example

After obtaining a server statistics snapshot:

```cpp
rix::ServerStats stats = server.stats();
if (stats.handler_rejections != 0)
{
    // Inspect application load and capacity policy.
}
```

## Members

### `lifecycle` {#lifecycle}

```cpp
ServerLifecycle lifecycle{ServerLifecycle::Ready};
```

Current lifecycle state.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1113)

### `accepted` {#accepted}

```cpp
std::uint64_t accepted{};
```

Total admitted TCP connections.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1124)

### `completed` {#completed}

```cpp
std::uint64_t completed{};
```

Connections retired without a recorded failure.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1136)

### `failed` {#failed}

```cpp
std::uint64_t failed{};
```

Connections retired with non-cancellation errors.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1149)

### `cancelled` {#cancelled}

```cpp
std::uint64_t cancelled{};
```

Connections retired because of cancellation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1157)

### `requests_received` {#requests-received}

```cpp
std::uint64_t requests_received{};
```

Number of HTTP requests successfully received.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1165)

### `requests_completed` {#requests-completed}

```cpp
std::uint64_t requests_completed{};
```

Number of HTTP request exchanges completed.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1176)

### `accept_failures` {#accept-failures}

```cpp
std::uint64_t accept_failures{};
```

Number of TCP acceptance failures.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1188)

### `handler_rejections` {#handler-rejections}

```cpp
std::uint64_t handler_rejections{};
```

Number of rejected handler submissions.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1196)

### `resource_limit_rejections` {#resource-limit-rejections}

```cpp
std::uint64_t resource_limit_rejections{};
```

Number of recognized resource-limit failures.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1207)

### `deadline_expirations` {#deadline-expirations}

```cpp
std::uint64_t deadline_expirations{};
```

Number of recognized deadline expirations.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1215)

### `active` {#active}

```cpp
std::size_t active{};
```

Number of currently active admitted connections.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1222)

### `peak_active` {#peak-active}

```cpp
std::size_t peak_active{};
```

Highest observed active connection count.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1230)

### `pending_tls_handshakes` {#pending-tls-handshakes}

```cpp
std::size_t pending_tls_handshakes{};
```

Connections currently negotiating TLS.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1240)

### `pending_handlers` {#pending-handlers}

```cpp
std::size_t pending_handlers{};
```

Number of handlers currently pending execution.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1248)

### `running_handlers` {#running-handlers}

```cpp
std::size_t running_handlers{};
```

Number of handlers currently executing.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1255)

### `reserved_message_bytes` {#reserved-message-bytes}

```cpp
std::size_t reserved_message_bytes{};
```

Current logical message capacity reservation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1269)

### `peak_reserved_message_bytes` {#peak-reserved-message-bytes}

```cpp
std::size_t peak_reserved_message_bytes{};
```

Peak logical message capacity reservation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1280)

### `last_error` {#last-error}

```cpp
std::optional<vix::Error> last_error{};
```

Most recently recorded server error.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1296)

## Related

- [Usage and behavior](/docs/production/observability/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
