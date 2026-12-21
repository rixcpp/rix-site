---
title: Request and response lifecycle
description: Trace parsing, dispatch, handler execution, response transfer and interruption.
route: /docs/architecture/request-lifecycle/
version: 0.1.0
---
# Request and response lifecycle

Vix HTTP receives a request head under configured limits, then Rix submits exchange work to a bounded worker resource. Rix selects the route. For an ordinary route, it buffers the body under the configured request-body ceiling before creating a borrowing `Request` and invoking middleware. A `stream_post` route instead receives a stream-backed `Request` and can consume body chunks while handling. The handler return is adapted to `Response`; a file response opens its file during transfer. Vix HTTP and Network perform the transfer.

```text
receive head → worker admission → route check → body handling → dispatch
      │              │                             │              │
      └── failure    rejection                 read failure   404/405 or middleware
                                                                  ↓
                                                            handler/response
                                                                  ↓
                                                                transfer
                                                               /        \
                                                          success     failure
                                                             ↓
                                                    completion callback
```

The diagram shows the ordinary buffered path; the streaming route reads body chunks in its handler. Even an unmatched request can require body handling before a 404 or 405 is produced. Not every exchange reaches a handler or callback. Middleware can short-circuit. An exception during dispatch can produce 500 before transfer. A body read or admission failure may end the connection without dispatch. Once transfer has started, an error or disconnect may end the connection without a replacement HTTP response. `on_complete` means the transfer path reported success, not that client application logic acknowledged the response.

`Request` and its string views borrow exchange data. A returned `Response` owns its text or serialized JSON, while `file` keeps a path to open later. Streaming uses caller-owned read buffers. See [resource ownership](/docs/architecture/resource-ownership/) and [error handling](/docs/framework/error-handling/).

For exact declarations, see [`rix::Request`](/docs/reference/request/request/) and [`rix::Response`](/docs/reference/response/response/).
