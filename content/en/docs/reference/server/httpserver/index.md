---
title: rix::HttpServer
description: Lower-level sequential HTTP server that serves one connection at a time through a Vix HTTP handler.
route: /docs/reference/server/httpserver/
version: 0.1.0
---
# rix::HttpServer

Lower-level sequential HTTP server that serves one connection at a time through a Vix HTTP handler. It is distinct from the concurrent `App` path.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L495)

Create, serve and close on the same thread. `serve_one` blocks for an exchange and accepts an optional Vix cancellation token. The type can be moved at construction but not copied or move-assigned.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class HttpServer final
{
public:
    static vix::Result<HttpServer> start(ServerConfig);

    HttpServer(HttpServer &&other) noexcept;

    HttpServer(const HttpServer &) = delete;

    HttpServer &operator=(const HttpServer &) = delete;

    HttpServer &operator=(HttpServer &&) = delete;

    ~HttpServer();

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
auto started = rix::HttpServer::start(config);
if (!started)
{
    return started.error();
}
```

## Members

### `start` {#start-f738783a}

```cpp
static vix::Result<HttpServer> start(ServerConfig);
```

Creates and starts a sequential HTTP server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L524)

### `HttpServer (overload 1)` {#httpserver-c5c8aa32}

```cpp
HttpServer(HttpServer &&other) noexcept;
```

Transfers HTTP server resource ownership.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L541)

### `HttpServer (overload 2)` {#httpserver-05da8e61}

```cpp
HttpServer(const HttpServer &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L544)

### `operator= (overload 1)` {#operator-e3e70b40}

```cpp
HttpServer &operator=(const HttpServer &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L547)

### `operator= (overload 2)` {#operator-0663aa78}

```cpp
HttpServer &operator=(HttpServer &&) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L550)

### `~HttpServer` {#httpserver-3fdb0b4b}

```cpp
~HttpServer();
```

Destroys the sequential HTTP server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L566)

### `local_endpoint` {#local-endpoint-276a56d6}

```cpp
vix::Result<vix::network::Endpoint>
    local_endpoint() const;
```

Returns the listening endpoint.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L587)

### `serve_one` {#serve-one-fbdbe98d}

```cpp
vix::Result<void> serve_one(
        const Handler &,
        vix::CancellationToken = {});
```

Accepts and processes one HTTP exchange.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L641)

### `close` {#close-38dec6f4}

```cpp
vix::Result<void> close();
```

Closes the sequential HTTP server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L669)

## Related

- [Usage and behavior](/docs/architecture/execution-model/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
