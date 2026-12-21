---
title: rix::ConcurrentHandler
description: Callback type accepted by the lower-level concurrent server.
route: /docs/reference/server/concurrenthandler/
version: 0.1.0
---
# rix::ConcurrentHandler

Callback type accepted by the lower-level concurrent server. It receives a Vix HTTP request and cancellation token and returns a Vix result containing a Vix HTTP response.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L427)

The callback can run concurrently for separate requests. It must synchronize shared state and observe cancellation in operations it controls. An arbitrary blocking callback cannot be forcibly unwound.

## Example

When constructing a lower-level server callback:

```cpp
rix::ConcurrentHandler handler =
    [](const vix::http::Request &request, vix::CancellationToken token)
        -> vix::Result<vix::http::Response>
{
    (void)request;
    (void)token;
    return vix::http::Response{};
};
```

## Declarations

### `ConcurrentHandler` {#concurrenthandler}

```cpp
using ConcurrentHandler =
      std::function<vix::Result<vix::http::Response>(
          const vix::http::Request &,
          vix::CancellationToken)>;
```

Cancellation-aware HTTP request handler.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L427)

## Related

- [Usage and behavior](/docs/architecture/concurrency/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
