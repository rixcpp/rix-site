---
title: Request validation
description: Validate baseline JSON fields, route parameters and queries with rix::Validation.
route: /docs/framework/validation/
version: 0.1.0
---
# Request validation

`rix::Validation` checks request data and retains the first failure. Construct it inside a handler from the current `Request`; it borrows that request. The approved interface includes `body_object()`, `required(field)`, `string(field, min, max)`, `integer(field, min, max)`, `boolean(field)`, `param(name, min, max)` and `query(name, min, max)`. `error()` returns an optional application response with status 400 and JSON error details. `value()` refers to the validator's parsed JSON value.

```cpp
app.post("/people", [](rix::Request &request) -> rix::Response
{
    rix::Validation validation{request};
    validation.body_object().required("name").string("name", 1, 80);
    if (auto error = validation.error())
    {
        return std::move(*error);
    }

    rix::Response response;
    response.created().json("accepted", true);
    return response;
});
```

This fragment needs `<utility>` and an existing `app`. Body field checks parse JSON lazily and require an object. `string` checks string type and length; `integer` accepts integral JSON numbers within its inclusive bounds, not numeric strings; `boolean` requires a JSON boolean. `param` and `query` check a token containing alphanumeric characters, `_` or `-`, within inclusive length bounds. The text check uses the C character classification rules, so it is not a Unicode identifier validator. Query lookup cannot distinguish missing from empty; a minimum length of zero can therefore accept either. Check these distinctions yourself when they matter.

Validation does not authorize a request, prove a filesystem path safe or enforce application invariants beyond the selected checks. Reusable rule sets and exception-based validation were added after the Registry baseline and are outside this guide. See [untrusted input](/docs/security/untrusted-input/).

For exact declarations, see [`rix::Validation`](/docs/reference/validation/validation/).
