---
title: JSON handling
description: Parse JSON request bodies, construct JSON responses and validate application data with Rix.
route: /docs/framework/json/
version: 0.1.0
---
# JSON handling

`rix::Json` is an alias of the JSON implementation packaged with Rix. Rix adds `rix::json(...)` for constructing an object from alternating keys and values, `Request::json_body()` for parsing a buffered request body, and `Response::json(...)` for serializing a response. The complete JSON value API belongs to its upstream implementation; Rix does not define a separate JSON type system.

```cpp
app.post("/echo", [](rix::Request &request)
{
    rix::Response response;
    auto data = request.json_body();
    if (!data)
    {
        response.status(400).text("Invalid JSON");
        return response;
    }
    response.json(*data);
    return response;
});
```

This route returns an application-chosen 400 for malformed JSON. Rix does not automatically convert every invalid JSON body into that response. `json_body()` yields `std::nullopt` on parse failure; valid JSON `null` remains a present value. Check object shape and field types separately, for example with [baseline validation](/docs/framework/validation/). Never treat parsing as authorization.

`Response::json(const Json&)` serializes with the JSON library and copies the encoded bytes into the response. The convenience overload `response.json("id", 42, "ok", true)` creates an object before serializing. The JSON library may allocate or throw on conversion or serialization; a handler exception can become an application 500 response, while transport failures after headers are sent cannot necessarily become a new HTTP response. See [error handling](/docs/framework/error-handling/).

For large inputs, the ordinary body is buffered subject to Vix HTTP limits before JSON parsing creates another representation. Account for both representations when selecting [resource limits](/docs/production/resource-limits/). JSON encoding, field semantics and schema validation remain application decisions.

For exact declarations, see [`rix::Json`](/docs/reference/json/json/) and [`rix::json`](/docs/reference/json/functions/).
