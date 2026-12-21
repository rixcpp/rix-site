---
title: Error handling
description: Distinguish application responses, Rix dispatch failures and Vix transport errors.
route: /docs/framework/error-handling/
version: 0.1.0
---
# Error handling

Use a response for an expected application outcome, and inspect `vix::Result` for server and stream operations. The baseline `App::run`, `run_https`, `stop` and streaming operations return Vix results. Registration and response construction can throw C++ exceptions for invalid arguments or state.

| Failure | Observable handling in the documented version |
| --- | --- |
| No matching path | Default 404 response. |
| Path matches, method does not | Default 405 response. |
| Handler or middleware throws | Dispatch catches it and constructs a 500 response if transfer has not begun. |
| Invalid JSON | `json_body()` returns `std::nullopt`; application chooses the response. |
| Validation failure | `Validation::error()` provides a 400 JSON response when used. |
| Bind, listener or TLS setup failure | `run` or `run_https` returns a failed Vix result. |
| Body, file or network transfer fails | Vix result or connection termination; another HTTP response may no longer be possible. |

The initial perimeter does not include configurable error handlers. Do not rely on an exception from a handler to implement an application protocol. Catch expected domain errors in application code and choose a response before transfer starts. Log diagnostics without exposing private information to clients. Vix owns transport, HTTP and TLS error identities; consult [Vix documentation](https://www.vixcpp.com/docs/) for those facilities. See [failure propagation](/docs/architecture/request-lifecycle/) and [observability](/docs/production/observability/).

For exact declarations, see [Rix server error identities](/docs/reference/server/errors/).
