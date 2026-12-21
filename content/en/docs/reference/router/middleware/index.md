---
title: rix::Middleware
description: Callable signature for synchronous middleware composition.
route: /docs/reference/router/middleware/
version: 0.1.0
---
# rix::Middleware

Callable signature for synchronous middleware composition. It receives the current `Request` and a one-use `Next` continuation, and returns a `Response`.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Router.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L247)

Application-wide middleware is registered with `App::use`; route-specific middleware follows the handler argument during route registration. The same callable can run for concurrent requests, so mutable shared captures need synchronization. Returning without calling `next()` short-circuits dispatch.

## Example

In server or application setup, with any referenced configuration values in scope:

```cpp
app.use([](rix::Request &request, rix::Next &next) -> rix::Response
{
    rix::Response response = next();
    response.header("X-Example", "1");
    return response;
});
```

## Declarations

### `Middleware` {#middleware}

```cpp
using Middleware =
      std::function<Response(Request &, Next &)>;
```

Callback type for request-processing middleware.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L247)

## Related

- [Usage and behavior](/docs/framework/middleware/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
