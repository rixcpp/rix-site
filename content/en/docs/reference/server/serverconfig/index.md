---
title: rix::ServerConfig
description: Base server configuration shared by sequential and concurrent HTTP and HTTPS servers.
route: /docs/reference/server/serverconfig/
version: 0.1.0
---
# rix::ServerConfig

Base server configuration shared by sequential and concurrent HTTP and HTTPS servers. It controls binding, listener backlog, exchange timeout and Vix HTTP message limits.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L240)

Numeric IPv4 or IPv6 binding is required. Startup validates the backlog, timeout and Vix HTTP ceilings. `port = 0` requests an OS-selected port for a direct server start; `App::run(port)` supplies its own port.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
struct ServerConfig
{
public:
    std::string bind_address{"127.0.0.1"};

    std::uint16_t port{0};

    std::uint32_t backlog{128};

    std::uint32_t operation_timeout_ms{5000};

    vix::http::Limits limits{};

};
```

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
rix::ServerConfig config;
config.bind_address = "127.0.0.1";
config.port = 0;
config.operation_timeout_ms = 5000;
```

## Members

### `bind_address` {#bind-address}

```cpp
std::string bind_address{"127.0.0.1"};
```

Numeric IPv4 or IPv6 address. The default binds loopback. An empty or unparsable address fails server startup.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L260)

### `port` {#port}

```cpp
std::uint16_t port{0};
```

Unsigned 16-bit TCP port. Zero requests an OS-assigned port for direct server start; `App::run(port)` replaces the stored port for that call.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L277)

### `backlog` {#backlog}

```cpp
std::uint32_t backlog{128};
```

Positive requested listener backlog. The operating system determines the effective queue behavior; zero fails validation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L301)

### `operation_timeout_ms` {#operation-timeout-ms}

```cpp
std::uint32_t operation_timeout_ms{5000};
```

Exchange operation deadline in milliseconds, accepted range 1 to 30000. It does not forcibly interrupt arbitrary user code.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L325)

### `limits` {#limits}

```cpp
vix::http::Limits limits{};
```

Vix HTTP `Limits`. Request/response body, header, trailer and aggregate ceilings interact and are validated against Vix maximums. See the configuration guide for every field and default.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L346)

## Related

- [Usage and behavior](/docs/production/configuration/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
