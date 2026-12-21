---
title: Streaming request bodies
description: Consume a POST body incrementally with stream_post and Request::read_body.
route: /docs/framework/streaming/
version: 0.1.0
---
# Streaming request bodies

`app.stream_post(path, handler)` dispatches a POST handler before assembling a complete body. Read it with `Request::read_body(std::span<std::byte>)`. The caller owns the buffer; the returned `vix::Result` contains a chunk count and an end-of-input flag. A failed result must be handled before using its value.

```cpp
app.stream_post("/count", [](rix::Request &request) -> rix::Response
{
    std::array<std::byte, 8192> buffer{};
    std::size_t total = 0;
    for (;;)
    {
        auto read = request.read_body(buffer);
        if (!read)
        {
            rix::Response failure;
            failure.status(400).text("Body transfer failed");
            return failure;
        }
        total += read.value().bytes;
        if (read.value().end)
        {
            break;
        }
    }

    rix::Response response;
    response.text(std::to_string(total));
    return response;
});
```

This fragment needs `<array>`, `<cstddef>` and `<string>`. The handler's response is not guaranteed to reach a client after a read failure; a disconnected transport cannot necessarily send it. A read can return fewer bytes than the buffer capacity. Continue until `end`, not until a short read. The buffer must be nonempty and no larger than `stream_chunk_bytes`. The total request stream is bounded by `max_stream_request_bytes`; an operation deadline or cancellation can interrupt transfer.

Streaming avoids retaining the entire body as one Rix buffer, but the transport, parser, handler and application can still allocate. The handler must finish or abandon body processing according to its protocol; Rix drains unread body data before reusing a connection where possible. Treat incoming bytes as untrusted, check a running total against application-specific limits, and handle partial application work on failure. See [resource limits](/docs/production/resource-limits/) and [request lifecycle](/docs/architecture/request-lifecycle/).

## Save a streamed body to a file {#save-to-file}

`Request::save_to(std::string_view destination)` returns `vix::Result<std::uint64_t>` with the byte count on success. It is available only for a streaming route; `Request::streaming()` reports whether the request has that stream. `save_to` creates a **new** destination file, writes the body in bounded chunks, flushes and closes it. An existing destination causes an error rather than an overwrite. On an incomplete transfer or file failure, Rix closes the file and attempts to remove the incomplete destination. Filesystem cleanup itself can fail, so inspect the destination when recovery matters.

The application must choose a unique authorized destination, create or secure its parent directory and control permissions and quota. Do not derive the destination directly from a path parameter, filename header or other client-controlled text. A failed save can occur after partial filesystem work, and a client disconnect may prevent an error response. See [file access security](/docs/security/file-responses/) and [Vix Files documentation](https://www.vixcpp.com/docs/domains/files/).

For exact declarations, see [`rix::Request`](/docs/reference/request/request/) and [`rix::StreamExchange`](/docs/reference/stream/streamexchange/).
