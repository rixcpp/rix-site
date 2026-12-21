---
title: rix::App
description: Owns route registrations, middleware and server configuration for a web application.
route: /docs/reference/router/app/
version: 0.1.0
---
# rix::App

Owns route registrations, middleware and server configuration for a web application. It adapts handlers to Rix requests and responses and runs HTTP or HTTPS through Vix-backed concurrent servers.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Router.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L333)

Register routes and middleware before serving. `run` and `run_https` block and return Vix results. `stop` can be called from another thread and requests cancellation immediately. Keep captured state alive until serving completes. Copy construction and assignment are deleted.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class App final
{
public:
    explicit App(ConcurrentServerConfig config = {});

    App(const App &) = delete;

    App &operator=(const App &) = delete;

    App &use(Middleware middleware);

    template <class F, class... M>
        App &get(
            std::string path,
            F &&handler,
            M &&...middleware);

    template <class F, class... M>
        App &post(
            std::string path,
            F &&handler,
            M &&...middleware);

    template <class F, class... M>
        App &put(
            std::string path,
            F &&handler,
            M &&...middleware);

    template <class F, class... M>
        App &del(
            std::string path,
            F &&handler,
            M &&...middleware);

    template <class F, class... M>
        App &options(
            std::string path,
            F &&handler,
            M &&...middleware);

    template <class F, class... M>
        App &stream_post(
            std::string path,
            F &&handler,
            M &&...middleware);

    vix::Result<ServerStats> run(
            std::uint16_t port);

    vix::Result<ServerStats> run_https(
            std::uint16_t port,
            vix::tls::TlsServerOptions tls);

    vix::Result<void> stop(
            std::uint32_t wait_ms = 5000);

    vix::Result<vix::network::Endpoint>
        local_endpoint() const;

};
```

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
rix::App app;
app.get("/health", []()
{
    return "ok";
});
auto result = app.run(8080);
if (!result)
{
    return 1;
}
```

## Members

### `App (overload 1)` {#app-56939d0a}

```cpp
explicit App(ConcurrentServerConfig config = {});
```

Constructs an application with server configuration.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L733)

### `App (overload 2)` {#app-60119c5d}

```cpp
App(const App &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L739)

### `operator=` {#operator-b3565585}

```cpp
App &operator=(const App &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L742)

### `use` {#use-24c195af}

```cpp
App &use(Middleware middleware);
```

Registers application-wide synchronous middleware before serving. Empty middleware throws `std::invalid_argument`; mutation while running throws `std::logic_error`.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L768)

### `get` {#get-5106e5b6}

```cpp
template <class F, class... M>
    App &get(
        std::string path,
        F &&handler,
        M &&...middleware);
```

Registers a GET route before serving. The path must be canonical; ambiguous same-method patterns are rejected. Middleware parameters are applied to this route.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L849)

### `post` {#post-5106e5b6}

```cpp
template <class F, class... M>
    App &post(
        std::string path,
        F &&handler,
        M &&...middleware);
```

Registers a POST route before serving. The path must be canonical; ambiguous same-method patterns are rejected. Middleware parameters are applied to this route.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L874)

### `put` {#put-5106e5b6}

```cpp
template <class F, class... M>
    App &put(
        std::string path,
        F &&handler,
        M &&...middleware);
```

Registers a PUT route before serving. The path must be canonical; ambiguous same-method patterns are rejected. Middleware parameters are applied to this route.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L949)

### `del` {#del-5106e5b6}

```cpp
template <class F, class... M>
    App &del(
        std::string path,
        F &&handler,
        M &&...middleware);
```

Registers a DELETE route before serving. The path must be canonical; ambiguous same-method patterns are rejected. Middleware parameters are applied to this route.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L974)

### `options` {#options-5106e5b6}

```cpp
template <class F, class... M>
    App &options(
        std::string path,
        F &&handler,
        M &&...middleware);
```

Registers a OPTIONS route before serving. The path must be canonical; ambiguous same-method patterns are rejected. Middleware parameters are applied to this route.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L999)

### `stream_post` {#stream-post-5106e5b6}

```cpp
template <class F, class... M>
    App &stream_post(
        std::string path,
        F &&handler,
        M &&...middleware);
```

Registers a POST route before serving. The path must be canonical; ambiguous same-method patterns are rejected. `stream_post` exposes incremental body reads.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L1034)

### `run` {#run-e52e9e70}

```cpp
vix::Result<ServerStats> run(
        std::uint16_t port);
```

Supplies the port, starts HTTP serving and blocks until it ends. Returns `vix::Result<ServerStats>`; binding and configuration failures return errors.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L1079)

### `run_https` {#run-https-7c0be3d8}

```cpp
vix::Result<ServerStats> run_https(
        std::uint16_t port,
        vix::tls::TlsServerOptions tls);
```

Like `run`, but composes Vix TLS server options. TLS setup or binding can fail before serving; handshakes can fail per connection.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L1114)

### `stop` {#stop-f09888be}

```cpp
vix::Result<void> stop(
        std::uint32_t wait_ms = 5000);
```

Requests cancellation immediately and waits up to `wait_ms`. It can be called from another thread; timeout does not forcibly terminate user code.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L1141)

### `local_endpoint` {#local-endpoint-276a56d6}

```cpp
vix::Result<vix::network::Endpoint>
    local_endpoint() const;
```

Returns the bound Vix endpoint while running, or a failed result if the application is not serving.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L1164)

## Related

- [Usage and behavior](/docs/framework/application/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
