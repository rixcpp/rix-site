---
title: Responses
description: Construct Rix status, text, JSON and header responses and distinguish construction from transfer.
route: /docs/framework/response/
version: 0.1.0
---
# Responses

`rix::Response` owns its configured HTTP response state. A handler can return it directly, or return a string-like value or `rix::Json` for conversion by `App`. Constructing a response only prepares data; the server transfers it after the handler returns.

```cpp
app.get("/ready", []()
{
    rix::Response response;
    response.status(200).header("Cache-Control", "no-store");
    response.text("ready");
    return response;
});
```

`status(unsigned)` accepts HTTP status numbers 200 through 599 in this release and throws `std::invalid_argument` outside that range. `created()` sets 201; `no_content()` sets 204. A 204, 205 or 304 response cannot carry a body through `text`, `json` or `file`; attempting one throws `std::logic_error`. A status change to one of those codes clears an earlier body. Header names are compared case-insensitively when `header(name, value)` replaces an existing field. Application code must choose valid headers and content types.

`text(value)` copies bytes into the response and sets `Content-Type: text/plain; charset=utf-8`. `json(value)` serializes a `rix::Json` value and sets `Content-Type: application/json`; serialization can allocate or throw. `file(path, content_type)` stores a path and media type for later transfer rather than loading the file during response construction. See [JSON](/docs/framework/json/) and [file responses](/docs/framework/file-responses/).

## Completion is conditional

`on_complete(callback)` stores a no-argument callback. The server invokes it after the response transfer path reports success. In the current implementation, failure before transfer completion skips the callback, and exceptions thrown by the callback are caught. Keep the callback short and keep captured objects alive until it can run. Successful transfer to the transport does not prove that remote application code processed the response. See [response lifecycle](/docs/architecture/request-lifecycle/) and [observability](/docs/production/observability/).

For exact declarations, see [`rix::Response`](/docs/reference/response/response/).
