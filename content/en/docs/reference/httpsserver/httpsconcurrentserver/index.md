---
title: rix::HttpsConcurrentServer
description: A concurrent HTTPS server with bounded handler admission.
route: /docs/reference/httpsserver/httpsconcurrentserver/
version: 0.1.0
---
# rix::HttpsConcurrent<wbr>Server

A concurrent HTTPS server with bounded handler admission. It composes Rix server policy with Vix TLS and Network facilities. This lower-level type is available in 0.1.0 but is not the Registry server's direct application interface.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/HttpsServer.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L483)

Construction validates server and TLS options. `serve` and `serve_stream` block while serving. `request_stop` requests cancellation; `stop` waits; `stop_gracefully` closes admission for a grace period before cancellation. A timed-out stop can leave accepted work running. Keep the server and callback captures alive until serving returns.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class HttpsConcurrentServer final
{
public:
    static vix::Result<HttpsConcurrentServer> start(
            ConcurrentServerConfig,
            vix::tls::TlsServerOptions);

    HttpsConcurrentServer(
            HttpsConcurrentServer &&) noexcept = default;

    HttpsConcurrentServer(
            const HttpsConcurrentServer &) = delete;

    HttpsConcurrentServer &operator=(
            const HttpsConcurrentServer &) = delete;

    HttpsConcurrentServer &operator=(
            HttpsConcurrentServer &&) = delete;

    ~HttpsConcurrentServer() = default;

    vix::Result<vix::network::Endpoint>
        local_endpoint() const;

    vix::Result<ServerStats> serve(Handler);

    vix::Result<ServerStats> serve(ConcurrentHandler);

    vix::Result<ServerStats> serve_stream(StreamingHandler);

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
vix::tls::TlsServerOptions tls;
tls.certificate_chain_file = certificate_path;
tls.private_key_file = private_key_path;
auto started = rix::HttpsConcurrentServer::start(config, tls);
if (!started)
{
    return started.error();
}
```

## Members

### `start` {#start-7e8328c0}

```cpp
static vix::Result<HttpsConcurrentServer> start(
        ConcurrentServerConfig,
        vix::tls::TlsServerOptions);
```

Creates a concurrent HTTPS server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L521)

### `HttpsConcurrentServer (overload 1)` {#httpsconcurrentserver-618bf79e}

```cpp
HttpsConcurrentServer(
        HttpsConcurrentServer &&) noexcept = default;
```

Move-constructs a concurrent HTTPS server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L538)

### `HttpsConcurrentServer (overload 2)` {#httpsconcurrentserver-a38e317d}

```cpp
HttpsConcurrentServer(
        const HttpsConcurrentServer &) = delete;
```

Disables copy construction.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L544)

### `operator= (overload 1)` {#operator-d5fdc84a}

```cpp
HttpsConcurrentServer &operator=(
        const HttpsConcurrentServer &) = delete;
```

Disables copy assignment.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L550)

### `operator= (overload 2)` {#operator-382dfb17}

```cpp
HttpsConcurrentServer &operator=(
        HttpsConcurrentServer &&) = delete;
```

Disables move assignment.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L556)

### `~HttpsConcurrentServer` {#httpsconcurrentserver-3fdb0b4b}

```cpp
~HttpsConcurrentServer() = default;
```

Destroys the concurrent server wrapper.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L578)

### `local_endpoint` {#local-endpoint-276a56d6}

```cpp
vix::Result<vix::network::Endpoint>
    local_endpoint() const;
```

Returns the bound HTTPS listening endpoint.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L599)

### `serve (overload 1)` {#serve-b81d090f}

```cpp
vix::Result<ServerStats> serve(Handler);
```

Serves HTTPS requests using a standard handler.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L648)

### `serve (overload 2)` {#serve-b8c7ba5c}

```cpp
vix::Result<ServerStats> serve(ConcurrentHandler);
```

Serves HTTPS requests with cancellation-aware handlers.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L686)

### `serve_stream` {#serve-stream-4f2be430}

```cpp
vix::Result<ServerStats> serve_stream(StreamingHandler);
```

Serves HTTPS requests using streaming handlers.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L728)

### `request_stop` {#request-stop-277af126}

```cpp
void request_stop() noexcept;
```

Requests cooperative server shutdown.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L754)

### `stop` {#stop-f09888be}

```cpp
vix::Result<void> stop(
        std::uint32_t wait_ms = 5000);
```

Requests shutdown and waits for completion.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L794)

### `stop_gracefully` {#stop-gracefully-ba7f409b}

```cpp
vix::Result<void> stop_gracefully(
        std::uint32_t grace_ms,
        std::uint32_t wait_ms = 5000);
```

Attempts graceful shutdown before cancellation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L846)

### `stats` {#stats-aac50a84}

```cpp
ServerStats stats() const;
```

Returns a snapshot of server statistics.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L879)

## Related

- [Usage and behavior](/docs/security/https/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
