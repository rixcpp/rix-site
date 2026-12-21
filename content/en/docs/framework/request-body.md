---
title: Request bodies
description: Read buffered HTTP bodies, parse JSON and choose streaming when a body must be consumed incrementally.
route: /docs/framework/request-body/
version: 0.1.0
---
# Request bodies

For an ordinary route, Rix collects the incoming request body before invoking the handler. `request.body()` returns a borrowed `std::string_view` of those bytes. The request body is bounded by `config.limits.request_body_bytes` and the related Vix HTTP message limits. A successful read does not establish that the bytes are text or valid JSON.

```cpp
app.post("/size", [](rix::Request &request)
{
    rix::Response response;
    response.text(std::to_string(request.body().size()));
    return response;
});
```

This fragment needs `<string>` and an existing `rix::App app`. The view remains tied to the current request. Copy only the data that must outlive the handler. Buffering up to the configured body ceiling can allocate per request; include concurrent requests and application allocations in a memory budget.

`request.json_body()` parses the buffered body into an owned `rix::Json` value wrapped in `std::optional`. It returns `std::nullopt` when parsing fails. A valid JSON `null` is a present `Json` value, so test the optional before testing the JSON type. The parser does not decide whether a value is authorized or meaningful. See [JSON handling](/docs/framework/json/) and [input security](/docs/security/untrusted-input/).

For a route registered with `stream_post`, use `request.read_body(buffer)` instead. Streaming routes do not first assemble a complete `request.body()` for the handler. Consume chunks until the returned Vix `StreamBodyChunk` has `end == true`, and handle a failed `vix::Result` before using its value. The supplied buffer belongs to the application. See [streaming](/docs/framework/streaming/).

When an authorized upload belongs in a new file, `Request::save_to` can consume the streamed body and write that file. It is restricted to streaming routes and creates a new destination rather than overwriting one. See [save a streamed body](/docs/framework/streaming/#save-to-file) for cleanup and path responsibilities.

A body exceeding configured limits can fail during parsing or transfer before a handler produces a response. Do not promise a particular HTTP status for every oversized or disconnected client. In one isolated 0.1.0 check, a buffered request one byte above the default 64 KiB body ceiling reset the connection rather than returning an application HTTP response. Configure limits with [resource management](/docs/production/resource-limits/) and upstream infrastructure in mind.

For exact declarations, see [`rix::Request`](/docs/reference/request/request/).
