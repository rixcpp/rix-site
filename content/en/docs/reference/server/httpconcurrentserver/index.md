---
title: rix::HttpConcurrentServer
description: Lower-level concurrent HTTP server with explicit handler callbacks, bounded admission and lifecycle operations.
route: /docs/reference/server/httpconcurrentserver/
version: 0.1.0
---
# rix::HttpConcurrent<wbr>Server

Lower-level concurrent HTTP server with explicit handler callbacks, bounded admission and lifecycle operations. `App` uses this server family internally; Registry code uses `App`, not this type directly.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1385)

`start` validates configuration and binds. `serve` and `serve_stream` block. `request_stop` is a non-waiting cancellation request; `stop` requests cancellation and waits. `stop_gracefully` first closes admission for a grace period, then requests cancellation if work remains. A timeout leaves accepted work to retire.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class HttpConcurrentServer final
{
public:
    static vix::Result<HttpConcurrentServer> start(
            ConcurrentServerConfig);

    HttpConcurrentServer(
            HttpConcurrentServer &&) noexcept = default;

    HttpConcurrentServer(
            const HttpConcurrentServer &) = delete;

    HttpConcurrentServer &operator=(
            const HttpConcurrentServer &) = delete;

    HttpConcurrentServer &operator=(
            HttpConcurrentServer &&) = delete;

    ~HttpConcurrentServer() = default;

    vix::Result<vix::network::Endpoint>
        local_endpoint() const;

    vix::Result<ServerStats> serve(Handler);

    vix::Result<ServerStats> serve(ConcurrentHandler);

    vix::Result<ServerStats> serve_stream(
            StreamingHandler);

    void request_stop() noexcept;

    vix::Result<void> stop(
            std::uint32_t wait_ms = 5000);

    vix::Result<void> stop_gracefully(
            std::uint32_t grace_ms,
            std::uint32_t wait_ms = 5000);

    ServerStats stats() const;

};
```

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
rix::ConcurrentServerConfig config;
auto started = rix::HttpConcurrentServer::start(config);
if (!started)
{
    return started.error();
}
```

## Members

### `start` {#start-448d153c}

```cpp
static vix::Result<HttpConcurrentServer> start(
        ConcurrentServerConfig);
```

Creates a concurrent HTTP server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1418)

### `HttpConcurrentServer (overload 1)` {#httpconcurrentserver-a1852cd0}

```cpp
HttpConcurrentServer(
        HttpConcurrentServer &&) noexcept = default;
```

Move-constructs a concurrent HTTP server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1432)

### `HttpConcurrentServer (overload 2)` {#httpconcurrentserver-ac90b86c}

```cpp
HttpConcurrentServer(
        const HttpConcurrentServer &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1436)

### `operator= (overload 1)` {#operator-e43568c9}

```cpp
HttpConcurrentServer &operator=(
        const HttpConcurrentServer &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1440)

### `operator= (overload 2)` {#operator-49de8f2a}

```cpp
HttpConcurrentServer &operator=(
        HttpConcurrentServer &&) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1444)

### `~HttpConcurrentServer` {#httpconcurrentserver-3fdb0b4b}

```cpp
~HttpConcurrentServer() = default;
```

Destroys the concurrent server wrapper.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1464)

### `local_endpoint` {#local-endpoint-276a56d6}

```cpp
vix::Result<vix::network::Endpoint>
    local_endpoint() const;
```

Returns the server's local listening endpoint.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1484)

### `serve (overload 1)` {#serve-b81d090f}

```cpp
vix::Result<ServerStats> serve(Handler);
```

Serves requests using a standard HTTP handler.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1522)

### `serve (overload 2)` {#serve-b8c7ba5c}

```cpp
vix::Result<ServerStats> serve(ConcurrentHandler);
```

Serves requests with cancellation-aware handlers.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1558)

### `serve_stream` {#serve-stream-4f2be430}

```cpp
vix::Result<ServerStats> serve_stream(
        StreamingHandler);
```

Starts concurrent streaming HTTP processing.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1602)

### `request_stop` {#request-stop-277af126}

```cpp
void request_stop() noexcept;
```

Requests cooperative shutdown without waiting.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1628)

### `stop` {#stop-f09888be}

```cpp
vix::Result<void> stop(
        std::uint32_t wait_ms = 5000);
```

Current core closes admission, requests cooperative cancellation and waits for finished state.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1666)

### `stop_gracefully` {#stop-gracefully-ba7f409b}

```cpp
vix::Result<void> stop_gracefully(
        std::uint32_t grace_ms,
        std::uint32_t wait_ms = 5000);
```

Current core closes admission, waits for admitted work through grace_ms, then requests cancellation if work remains and waits up to wait_ms.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1720)

### `stats` {#stats-aac50a84}

```cpp
ServerStats stats() const;
```

Returns a snapshot of server statistics.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L1753)

## Related

- [Usage and behavior](/docs/production/graceful-shutdown/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
