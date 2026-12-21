---
title: rix::HttpsServer
description: A sequential HTTPS server for explicit, one-connection serving.
route: /docs/reference/httpsserver/httpsserver/
version: 0.1.0
---
# rix::HttpsServer

A sequential HTTPS server for explicit, one-connection serving. TLS configuration belongs to Vix. This lower-level interface is published but is not directly used by the Registry application.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/HttpsServer.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L125)

Create, serve and close on the same thread. `serve_one` blocks for one exchange and accepts an optional Vix cancellation token. `close` retires the listener; check its result. The type is movable but cannot be copied.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class HttpsServer final
{
public:
    static vix::Result<HttpsServer> start(
            ServerConfig,
            vix::tls::TlsServerOptions);

    HttpsServer(HttpsServer &&other) noexcept;

    HttpsServer(const HttpsServer &) = delete;

    HttpsServer &operator=(const HttpsServer &) = delete;

    HttpsServer &operator=(HttpsServer &&) = delete;

    ~HttpsServer();

    vix::Result<vix::network::Endpoint>
        local_endpoint() const;

    vix::Result<void> serve_one(
            const Handler &,
            vix::CancellationToken = {});

    vix::Result<void> close();

};
```

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
rix::ServerConfig config;
vix::tls::TlsServerOptions tls;
tls.certificate_chain_file = certificate_path;
tls.private_key_file = private_key_path;
auto started = rix::HttpsServer::start(config, tls);
if (!started)
{
    return started.error();
}
```

## Members

### `start` {#start-ce16b4d0}

```cpp
static vix::Result<HttpsServer> start(
        ServerConfig,
        vix::tls::TlsServerOptions);
```

Creates and starts a sequential HTTPS server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L170)

### `HttpsServer (overload 1)` {#httpsserver-aadce986}

```cpp
HttpsServer(HttpsServer &&other) noexcept;
```

Transfers ownership from another HTTPS server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L193)

### `HttpsServer (overload 2)` {#httpsserver-fcc30ceb}

```cpp
HttpsServer(const HttpsServer &) = delete;
```

Disables copying of HTTPS server ownership.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L201)

### `operator= (overload 1)` {#operator-3057d363}

```cpp
HttpsServer &operator=(const HttpsServer &) = delete;
```

Disables copy assignment.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L209)

### `operator= (overload 2)` {#operator-65257a6b}

```cpp
HttpsServer &operator=(HttpsServer &&) = delete;
```

Disables move assignment.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L218)

### `~HttpsServer` {#httpsserver-3fdb0b4b}

```cpp
~HttpsServer();
```

Destroys the HTTPS server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L236)

### `local_endpoint` {#local-endpoint-276a56d6}

```cpp
vix::Result<vix::network::Endpoint>
    local_endpoint() const;
```

Returns the local endpoint of the HTTPS listener.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L262)

### `serve_one` {#serve-one-fbdbe98d}

```cpp
vix::Result<void> serve_one(
        const Handler &,
        vix::CancellationToken = {});
```

Accepts and processes one HTTPS exchange.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L326)

### `close` {#close-38dec6f4}

```cpp
vix::Result<void> close();
```

Closes the sequential HTTPS server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp#L356)

## Related

- [Usage and behavior](/docs/security/https/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
