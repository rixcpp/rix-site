---
title: rix::Handler
description: Callback type for a lower-level sequential or concurrent server.
route: /docs/reference/server/handler/
version: 0.1.0
---
# rix::Handler

Callback type for a lower-level sequential or concurrent server. It maps a Vix HTTP request to a Vix result containing a Vix HTTP response.

Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.

**Header:** `<rix/Server.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L389)

The callback returns a Vix result, not a Rix `Response`. The sequential server invokes it on its serving thread; concurrent serving can invoke callbacks on workers. Capture lifetimes must cover execution.

## Example

When constructing a lower-level server callback:

```cpp
rix::Handler handler = [](const vix::http::Request &request)
    -> vix::Result<vix::http::Response>
{
    (void)request;
    return vix::http::Response{};
};
```

## Declarations

### `Handler` {#handler}

```cpp
using Handler =
      std::function<vix::Result<vix::http::Response>(
          const vix::http::Request &)>;
```

Callback type for processing one HTTP request.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp#L389)

## Related

- [Usage and behavior](/docs/architecture/execution-model/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
