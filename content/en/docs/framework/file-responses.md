---
title: File responses
description: Return a selected file with rix::Response::file and handle transfer failures safely.
route: /docs/framework/file-responses/
version: 0.1.0
---
# File responses

`Response::file(path, content_type)` records a file path and media type. The file is opened after the handler returns, during response transfer. An empty path throws `std::invalid_argument`. Constructing a file response does not prove that the file exists or can be read.

```cpp
app.get("/manual", []() -> rix::Response
{
    rix::Response response;
    response.file("public/manual.pdf", "application/pdf");
    return response;
});
```

This fragment uses a fixed application-selected path. If opening fails, the server may produce a 404 for a missing file or a 500 for another opening error while a response is still possible. A failure during transfer can terminate the connection without a new HTTP response. The configured stream response limit applies to file size, and the file transfer uses the underlying Vix file and transport facilities. `on_complete` runs only after the transfer path reports success; it is not a proof that the remote application processed the file.

Keep files available until transfer completes. Choose a valid media type and control caching and download headers for your application. Do not concatenate a client parameter into a filesystem path. Authorize access, confine selection to an intended directory and account for symlinks and races. See [file access security](/docs/security/file-responses/).

For exact declarations, see [`rix::Response::file`](/docs/reference/response/response/#file-0fe26b3d) and [`rix::Response::FileBody`](/docs/reference/response/filebody/).
