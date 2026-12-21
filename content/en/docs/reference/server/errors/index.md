---
title: Rix server error identities
description: Rix declares six server error identities of the Vix-owned `vix::ErrorIdentity` type.
route: /docs/reference/server/errors/
version: 0.1.0
---
# Rix server error identities

Rix declares six server error identities of the Vix-owned `vix::ErrorIdentity` type. They identify selected configuration, lifecycle, cancellation and handler failures.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L99)

A failed `vix::Result` carries an error identity and message. Other failures can originate from Vix Network, HTTP, TLS, Files or Concurrency; these six constants do not enumerate every possible failure. A transport error after partial transfer may not become an HTTP response.

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
auto started = rix::HttpServer::start(config);
if (!started && started.error().identity() == rix::invalid_configuration)
{
    // Report an invalid server configuration.
}
```

## Declarations

### `invalid_configuration` {#invalid-configuration}

```cpp
inline constexpr auto invalid_configuration =
      vix::ErrorIdentity::define<"rix.server">(1);
```

Error identity for invalid server configuration.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L99)

### `server_stopped` {#server-stopped}

```cpp
inline constexpr auto server_stopped =
      vix::ErrorIdentity::define<"rix.server">(2);
```

Error identity for an unavailable or stopped server.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L113)

### `operation_cancelled` {#operation-cancelled}

```cpp
inline constexpr auto operation_cancelled =
      vix::ErrorIdentity::define<"rix.server">(3);
```

Error identity for a cancelled server operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L133)

### `invalid_handler` {#invalid-handler}

```cpp
inline constexpr auto invalid_handler =
      vix::ErrorIdentity::define<"rix.server">(4);
```

Error identity for an invalid server handler.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L149)

### `shutdown_incomplete` {#shutdown-incomplete}

```cpp
inline constexpr auto shutdown_incomplete =
      vix::ErrorIdentity::define<"rix.server">(5);
```

Error identity for incomplete server shutdown.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L168)

### `server_already_running` {#server-already-running}

```cpp
inline constexpr auto server_already_running =
      vix::ErrorIdentity::define<"rix.server">(6);
```

Error identity for repeated server execution.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L183)

## Related

- [Usage and behavior](/docs/framework/error-handling/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
