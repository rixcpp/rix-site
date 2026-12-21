---
title: rix::Response::FileBody
description: Metadata for a file selected by `Response::file`.
route: /docs/reference/response/filebody/
version: 0.1.0
---
# rix::Response::FileBody

Metadata for a file selected by `Response::file`. The response stores a path and declared media type, then opens the file during transfer.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Response.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L161)

The path is application-selected. Constructing `FileBody` or calling `file` does not establish existence, authorization or successful delivery. Keep the file available through transfer.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
struct FileBody
{
public:
    std::string path;

    std::string content_type;

};
```

## Example

Inside a route handler or middleware callback with the named objects in scope:

```cpp
rix::Response response;
response.file("public/manual.pdf", "application/pdf");
```

## Members

### `path` {#path}

```cpp
std::string path;
```

Filesystem path of the response file.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L176)

### `content_type` {#content-type}

```cpp
std::string content_type;
```

Declared media type of the response file.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L191)

## Related

- [Usage and behavior](/docs/framework/file-responses/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
