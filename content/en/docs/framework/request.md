---
title: Request data
description: Access Rix request methods, paths, route parameters, queries and headers with correct lifetimes.
route: /docs/framework/request/
version: 0.1.0
---
# Request data

`rix::Request` is the handler-facing view of an incoming Vix HTTP request and matched route parameters. It does not own the underlying HTTP request or parameter collection. Use it during the handler or middleware call; copy values into application-owned storage before retaining them for later work.

| Operation | Result | Missing value |
| --- | --- | --- |
| `method()` | Borrowed method `std::string_view` | A request always has a parsed method. |
| `target()` | Borrowed request target | Depends on the received request. |
| `path()` | Borrowed target before `?` | Empty only for an empty target. |
| `param(name)` | Borrowed route parameter | Empty view. |
| `query(name)` | Borrowed query value | Empty view. |
| `header(name)` | Borrowed header value | Empty view. |

## Route parameters {#route-parameters}

Parameters come from the selected route pattern. A `{name}` segment captures one nonempty path segment. `param("name")` returns the matched text, without proving that it is a number, identifier or safe path. Use `rix::Validation::param` for its documented token check or perform application-specific conversion. The initial documented accessor does not distinguish an absent parameter name from a present empty value; a matched parameter segment itself is nonempty.

## Query parameters {#query-parameters}

`query("page")` looks for the first matching name in the target after `?`, splitting pairs at `&` and the first `=`. It returns an empty view both when the name is missing and when it has no value. Query text is not application-validated by this accessor. A local request for `/items?q=a%20b` retained the percent-encoded characters in the value. Define decoding, duplicate-key and empty-value policy at the application boundary when those differences matter.

```cpp
app.get("/items", [](rix::Request &request)
{
    rix::Response response;
    response.text(request.query("q"));
    return response;
});
```

## Headers {#headers}

`header("Content-Type")` searches request headers without case sensitivity and returns the first matching field value. Missing and empty values both appear as an empty view. A header name or value supplied by a client is untrusted data. The accessor does not authenticate forwarding headers or make their values suitable for security decisions.

Buffered and streaming request bodies have different lifetimes and limits. See [request bodies](/docs/framework/request-body/), [JSON](/docs/framework/json/) and [streaming](/docs/framework/streaming/).

For exact declarations, see [`rix::Request`](/docs/reference/request/request/).
