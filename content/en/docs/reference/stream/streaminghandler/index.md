---
title: rix::StreamingHandler
description: Callback type for a lower-level streaming server.
route: /docs/reference/stream/streaminghandler/
version: 0.1.0
---
# rix::StreamingHandler

Callback type for a lower-level streaming server. It receives a parsed Vix request head, `StreamExchange` and Vix cancellation token, then returns a Vix result.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/Stream.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L815)

The callback must finish or fail the exchange according to the streaming operations. Its borrowed head and exchange must not be retained after invocation. `App::stream_post` adapts an application handler with `Request` instead.

## Example

When constructing a lower-level streaming callback:

```cpp
rix::StreamingHandler handler =
    [](const vix::http::StreamRequestHead &head,
       rix::StreamExchange &exchange,
       vix::CancellationToken token) -> vix::Result<void>
{
    (void)head;
    (void)token;
    vix::http::Response response;
    auto begun = exchange.begin_response(response, 0);
    if (!begun)
    {
        return begun.error();
    }
    return exchange.finish_response();
};
```

## Declarations

### `StreamingHandler` {#streaminghandler}

```cpp
using StreamingHandler =
      std::function<vix::Result<void>(
          const vix::http::StreamRequestHead &,
          StreamExchange &,
          vix::CancellationToken)>;
```

Callback type for processing a streaming HTTP request.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L815)

## Related

- [Usage and behavior](/docs/framework/streaming/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
