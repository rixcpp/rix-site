---
title: Server configuration
description: Configure the approved Rix server fields, defaults, ranges and HTTP limits.
route: /docs/production/configuration/
version: 0.1.0
---
# Server configuration

Pass `rix::ConcurrentServerConfig` to the `App` constructor before registering handlers. `App::run(port)` or `run_https(port, tls)` supplies the listening port for that serving call. Use a numeric IPv4 or IPv6 `bind_address`. Invalid configuration fails the serving operation through `vix::Result` with the Rix `invalid_configuration` identity where validation detects it.

```cpp
#include <rix/rix.hpp>
#include <vix/Print.hpp>

int main()
{
    rix::ConcurrentServerConfig config;
    config.bind_address = "127.0.0.1";
    config.max_active_connections = 32;
    config.handler_workers = 2;
    config.pending_handlers = 2;
    config.limits.request_body_bytes = 65536;

    rix::App app{config};
    app.get("/health", []()
    {
        return "ok";
    });

    auto result = app.run(8080);
    if (!result)
    {
        (void)vix::print("Rix server failed:", result.error().message());
        return 1;
    }
    return 0;
}
```

This complete example uses the published 0.1.0 package and serves `GET /health` locally. It states the defaults explicitly for illustration; choose values for your workload and hardware after measuring actual behavior. `run` blocks until the server stops. The [first application](/docs/first-application/) has the full Vix project commands.

| Field | Default | Accepted values and effect |
| --- | --- | --- |
| `bind_address` | `127.0.0.1` | Numeric local IPv4 or IPv6 bind address. |
| `port` | `0` | `uint16_t`; zero asks the OS for a port. `App::run(port)` supplies its own port. |
| `backlog` | `128` | Positive listener backlog request; actual queue behavior is OS-dependent. |
| `operation_timeout_ms` | `5000` | 1–30000 ms exchange operation deadline; not a user-code execution limit. |
| `max_active_connections` | `32` | 1–1024 admitted connections, including pending TLS handshakes. |
| `handler_workers` | `2` | 1–64 fixed Vix handler workers. |
| `pending_handlers` | `2` | 0–1024 additional bounded handler work slots. |
| `max_reserved_message_bytes` | `0` | Logical aggregate reservation; zero derives a budget from connection count and HTTP message ceilings. A nonzero value must reserve at least one connection. It is not process RSS. |
| `keep_alive` | `false` | Opt in to persistent HTTP connections. |
| `max_requests_per_connection` | `100` | 1–10000 exchanges on a persistent connection. |
| `idle_timeout_ms` | `5000` | 1–30000 ms between exchanges on a persistent connection. |
| `max_stream_request_bytes` | 64 MiB | 1 byte–1 GiB total streamed request body. |
| `max_stream_response_bytes` | 64 MiB | 1 byte–1 GiB total streamed response or file body. |
| `stream_chunk_bytes` | `16384` | 1–16384 bytes per streaming operation. |
| `limits` | Vix HTTP defaults | `vix::http::Limits`; see below. |

`limits` is owned by Vix HTTP. Its default fields are: `request_body_bytes` 65536, `response_body_bytes` 65536, `start_line_bytes` 8192, `header_bytes` 32768, `header_fields` 100, `trailer_bytes` 8192, `trailer_fields` 32, `total_decoded_message_bytes` 131072 and `serialized_message_bytes` 131072. Byte fields are byte ceilings; field counts are counts. These limits interact: raising a body ceiling without enough total-message capacity can still reject a request. Start-line, header, trailer and aggregate message ceilings must be positive; request and response body ceilings may be zero. Every field must remain within the Vix defaults, and the ceilings must be internally consistent; consult [Vix HTTP documentation](https://www.vixcpp.com/docs/domains/http/) for the underlying parser contract.

The defaults are starting values, not a universal production recommendation. The active-connection count, message ceilings and reservation budget interact; worker and pending counts constrain execution separately. See [resource limits](/docs/production/resource-limits/), [timeouts](/docs/production/timeouts/) and [HTTPS](/docs/security/https/).

For exact declarations, see [`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/).
