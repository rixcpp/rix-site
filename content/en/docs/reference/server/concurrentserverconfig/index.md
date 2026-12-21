---
title: rix::ConcurrentServerConfig
description: Extends `ServerConfig` with concurrent admission, handler, persistent-connection and streaming limits.
route: /docs/reference/server/concurrentserverconfig/
version: 0.1.0
---
# rix::Concurrent<wbr>ServerConfig

Extends `ServerConfig` with concurrent admission, handler, persistent-connection and streaming limits. It is used by `App` and the lower-level concurrent servers.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L763)

Validation occurs during server startup. Connection capacity, worker capacity and pending-work capacity are separate. `max_reserved_message_bytes` is a logical reservation budget, not a resident-memory ceiling. The inherited `ServerConfig` fields and Vix HTTP limits also apply.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
struct ConcurrentServerConfig : ServerConfig
{
public:
    std::size_t max_active_connections{32};

    std::size_t handler_workers{2};

    std::size_t pending_handlers{2};

    std::size_t max_reserved_message_bytes{0};

    bool keep_alive{false};

    std::size_t max_requests_per_connection{100};

    std::uint32_t idle_timeout_ms{5000};

    std::size_t max_stream_request_bytes{
            64 * 1024 * 1024};

    std::size_t max_stream_response_bytes{
            64 * 1024 * 1024};

    std::size_t stream_chunk_bytes{16384};

};
```

Inherited binding and HTTP limit fields are listed under [ServerConfig](/docs/reference/server/serverconfig/).

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
rix::ConcurrentServerConfig config;
config.max_active_connections = 32;
config.handler_workers = 2;
config.pending_handlers = 2;
```

## Members

### `max_active_connections` {#max-active-connections}

```cpp
std::size_t max_active_connections{32};
```

Accepted range 1 to 1024. Counts admitted connections, including pending TLS handshakes, not simultaneously running handlers.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L784)

### `handler_workers` {#handler-workers}

```cpp
std::size_t handler_workers{2};
```

Accepted range 1 to 64. Fixed Vix Concurrency worker count; blocking callbacks occupy workers.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L803)

### `pending_handlers` {#pending-handlers}

```cpp
std::size_t pending_handlers{2};
```

Accepted range 0 to 1024. Additional bounded handler work slots; exhaustion can reject work without an HTTP response.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L822)

### `max_reserved_message_bytes` {#max-reserved-message-bytes}

```cpp
std::size_t max_reserved_message_bytes{0};
```

Zero derives a logical budget. A nonzero value must cover at least one per-connection reservation. It can lower admission capacity but does not cap process RSS.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L854)

### `keep_alive` {#keep-alive}

```cpp
bool keep_alive{false};
```

False by default. When true, connection reuse is subject to request-count and idle limits.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L875)

### `max_requests_per_connection` {#max-requests-per-connection}

```cpp
std::size_t max_requests_per_connection{100};
```

Accepted range 1 to 10000. Applies to an opted-in persistent connection; the field is validated even when keep-alive is disabled.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L895)

### `idle_timeout_ms` {#idle-timeout-ms}

```cpp
std::uint32_t idle_timeout_ms{5000};
```

Accepted range 1 to 30000 milliseconds between persistent exchanges. It is not the overall handler duration limit.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L914)

### `max_stream_request_bytes` {#max-stream-request-bytes}

```cpp
std::size_t max_stream_request_bytes{
        64 * 1024 * 1024};
```

Accepted range 1 byte to 1 GiB for the total streamed request body. Application parsing and storage can have separate limits.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L937)

### `max_stream_response_bytes` {#max-stream-response-bytes}

```cpp
std::size_t max_stream_response_bytes{
        64 * 1024 * 1024};
```

Accepted range 1 byte to 1 GiB for streamed response and file transfer bodies.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L957)

### `stream_chunk_bytes` {#stream-chunk-bytes}

```cpp
std::size_t stream_chunk_bytes{16384};
```

Accepted range 1 to 16384 bytes per streaming operation. Application buffers passed to `read_body` must fit.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L978)

## Related

- [Usage and behavior](/docs/production/configuration/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
