---
title: Middleware
description: Register Rix middleware, control continuation and understand ordering and lifetime.
route: /docs/framework/middleware/
version: 0.1.0
---
# Middleware

`rix::Middleware` is a callable returning `rix::Response` from `(rix::Request&, rix::Next&)`. Register application-wide middleware with `app.use(...)`, or pass route-specific middleware after the handler in a route registration call. Register both before starting the server.

```cpp
app.use([](rix::Request &request, rix::Next &next) -> rix::Response
{
    rix::Response response = next();
    response.header("X-Application", "example");
    return response;
});
```

This fragment belongs inside application setup. The incoming `Request` is borrowed. `next()` invokes the next middleware or handler and returns its response. Middleware registered earlier encloses middleware registered later; route middleware follows application-wide middleware. Code before `next()` executes on the way in, and code after it executes on the way out. A middleware can return its own response without calling `next()` to stop dispatch. `Next` can be invoked once; a second call throws `std::logic_error`.

Middleware is synchronous in this interface. Do not retain `Request` or `Next` for work after the call returns. Exceptions propagate to the application dispatch boundary, which can produce a 500 response when a response is still possible. Concurrent requests can call the same middleware object; synchronize mutable captures. Header changes after `next()` change the constructed response, not bytes already transferred. See [response lifecycle](/docs/architecture/request-lifecycle/) and [concurrency](/docs/architecture/concurrency/).

For exact declarations, see [`rix::Middleware`](/docs/reference/router/middleware/) and [`rix::Next`](/docs/reference/router/next/).
