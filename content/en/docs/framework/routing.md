---
title: Routing
description: Register HTTP routes, match literal and parameter paths and handle unmatched methods in Rix.
route: /docs/framework/routing/
version: 0.1.0
---
# Routing

Register routes on `rix::App` before calling `run` or `run_https`. The initial documented methods are `get`, `post`, `put`, `del` for HTTP DELETE and `options`. `stream_post` registers a POST route whose request body is available as a stream.

```cpp
app.get("/packages", list_packages);
app.get("/packages/{name}", show_package);
app.post("/packages", create_package);
app.put("/packages/{name}", replace_package);
app.del("/packages/{name}", remove_package);
app.options("/packages", preflight);
```

These are route-registration fragments: each named handler must have a supported [application handler form](/docs/framework/application/). The `App` owns the adapted callable. Do not infer support for other methods from this list. The published 0.1.0 package contains additional method handling outside the initial documented perimeter.

## Paths and parameters {#paths-and-parameters}

Paths must be absolute and canonical: `/` is valid; a non-root trailing slash, an empty segment, `?` or `#` in the registration path is rejected with `std::invalid_argument`. A named parameter occupies a whole segment, for example `{name}`. Its name begins with a letter or underscore and continues with letters, digits or underscores. Route registration rejects malformed parameter syntax. An incoming non-root trailing slash is matched by the current segment matcher: a registered `/foo` route also handled `/foo/` in a local 0.1.0 request. Do not use this behavior as a normalization or authorization policy; define canonical URLs in the application or proxy when that distinction matters.

```cpp
app.get("/packages/{name}", [](rix::Request &request)
{
    rix::Response response;
    response.text(request.param("name"));
    return response;
});
```

`request.param("name")` returns a borrowed `std::string_view`. An unknown name gives an empty view. Parameter values are path segments as received by Rix; the accessor does not establish semantic validation or filesystem safety. In a local 0.1.0 request, `/packages/a%20b` produced `a%20b` as the parameter value. Apply [validation](/docs/framework/validation/) and any decoding policy your application requires.

For the same HTTP method, a route with more matching literal segments takes precedence over one with parameter segments. If equally matching patterns have the same literal/parameter structure, registration rejects the ambiguity rather than making order the public selection rule. Registering the same pattern twice for the same method is rejected. Paths for different methods can coexist.

By default, a path with no matching route receives 404. A matching path with an unsupported method receives 405. These are application dispatch responses; middleware and additional published method negotiation can alter the final response in 0.1.0. Do not depend on an implicit response for an application protocol rule without testing that rule. See [error handling](/docs/framework/error-handling/).

For exact declarations, see [`rix::App` route methods](/docs/reference/router/app/) and [`rix::Request::param`](/docs/reference/request/request/#param-d1b85b01).
