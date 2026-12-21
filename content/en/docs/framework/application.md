---
title: Application and handlers
description: Configure rix::App, register handlers and understand application ownership and execution.
route: /docs/framework/application/
version: 0.1.0
---
# Application and handlers

`rix::App` holds the server configuration, registered routes and application-wide middleware. Construct it before registering routes, then call `run` for HTTP or `run_https` for HTTPS. Both serving calls block until execution ends and return `vix::Result<rix::ServerStats>`.

```cpp
rix::ConcurrentServerConfig config;
config.max_active_connections = 32;

rix::App app{config};
app.get("/health", []()
{
    return "ok";
});
```

The fragment belongs inside a function with `<rix/rix.hpp>` included. `App` is not copyable. It owns the adapted handler callables, but a lambda capture by reference still borrows the captured object. Keep captured state alive while handlers can run. Route and middleware registration can throw for invalid input, and registration after serving starts throws `std::logic_error`. Finish configuration before starting the server.

## Handler forms

The application adapter accepts a callable invoked as `()`, `(rix::Request&)` or `(rix::Request&, rix::Response&)`. A callable can return `rix::Response`, `vix::http::Response`, `rix::Json` or a string-like value. A `void` handler uses the response supplied by the adapter. Unsupported forms fail at compilation. A non-void return becomes the response; changes to a separately supplied `Response&` are not merged into another returned value.

```cpp
app.get("/items/{id}", [](rix::Request &request)
{
    rix::Response response;
    response.text(request.param("id"));
    return response;
});
```

The `Request` passed to a handler is a view of data associated with the current exchange. Do not retain it or its returned string views after the handler. Concurrent requests can invoke the same handler object at the same time; synchronize shared mutable captures. See [concurrency](/docs/architecture/concurrency/) and [resource ownership](/docs/architecture/resource-ownership/).

`run(port)` uses the stored configuration with the supplied port. Start failures return an error instead of entering the serving loop. `stop(wait_ms)` may be called while serving to request shutdown and wait; it does not forcibly terminate arbitrary handler code. See [server lifecycle](/docs/framework/server-lifecycle/).

For exact declarations, see [`rix::App`](/docs/reference/router/app/).
