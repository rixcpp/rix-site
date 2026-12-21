---
title: rix::Request
description: Handler-facing view of the current HTTP exchange.
route: /docs/reference/request/request/
version: 0.1.0
---
# rix::Request

Handler-facing view of the current HTTP exchange. It exposes method, target, path, parameters, headers, buffered body, JSON and streaming operations.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Request.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L135)

The `Request` borrows the Vix HTTP request, route parameters and optional stream exchange. Do not retain it or returned string views after the handler or middleware call. `set` and `context` hold request-local JSON values; the same `Request` is not generally thread-safe. Missing query, parameter and header values appear as empty views.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class Request
{
public:
    std::string_view method() const noexcept;

    std::string_view target() const noexcept;

    std::string_view path() const noexcept;

    std::string_view query(
            std::string_view name) const noexcept;

    std::string_view param(
            std::string_view name) const noexcept;

    std::string_view header(
            std::string_view name) const noexcept;

    std::string_view body() const noexcept;

    std::optional<Json> json_body() const;

    bool streaming() const noexcept;

    vix::Result<vix::http::StreamBodyChunk>
        read_body(std::span<std::byte> buffer);

    vix::Result<std::uint64_t> save_to(
            std::string_view path);

    void set(std::string key, Json value);

    const Json *context(
            std::string_view key) const;

};
```

## Example

Inside a route handler or middleware callback with the named objects in scope:

```cpp
std::string item_id{request.param("id")};
std::string_view agent = request.header("User-Agent");
// Copy agent before retaining it beyond this handler.
```

## Members

### `method` {#method-7cc406dc}

```cpp
std::string_view method() const noexcept;
```

Returns the HTTP request method.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L213)

### `target` {#target-7cc406dc}

```cpp
std::string_view target() const noexcept;
```

Returns the original HTTP request target.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L276)

### `path` {#path-7cc406dc}

```cpp
std::string_view path() const noexcept;
```

Returns the path component of the request target.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L310)

### `query` {#query-d1b85b01}

```cpp
std::string_view query(
        std::string_view name) const noexcept;
```

Returns the first matching query value. Missing and present-empty values both return an empty view; this accessor does not percent-decode or validate the value.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L347)

### `param` {#param-d1b85b01}

```cpp
std::string_view param(
        std::string_view name) const noexcept;
```

Returns a borrowed segment captured by the selected route. An unknown parameter name returns an empty view. Interpret and validate the text in application code.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L428)

### `header` {#header-d1b85b01}

```cpp
std::string_view header(
        std::string_view name) const noexcept;
```

Matches header names without case sensitivity and returns the first matching borrowed value. Missing and empty values are not distinguished.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L495)

### `body` {#body-7cc406dc}

```cpp
std::string_view body() const noexcept;
```

Returns a borrowed view of the buffered body. A streaming route does not first assemble that full body for the handler.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L580)

### `json_body` {#json-body-7faca89c}

```cpp
std::optional<Json> json_body() const;
```

Returns an owned optional JSON value. Parse failure yields `std::nullopt`; valid JSON `null` remains present. It does not validate field semantics.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L628)

### `streaming` {#streaming-6d2024f6}

```cpp
bool streaming() const noexcept;
```

Indicates whether the request has a streaming exchange.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L650)

### `read_body` {#read-body-450dc266}

```cpp
vix::Result<vix::http::StreamBodyChunk>
    read_body(std::span<std::byte> buffer);
```

Only valid for a streaming route. Returns a Vix result with `bytes` and `end`; the caller owns the span, and a short read is not necessarily end-of-input.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L745)

### `save_to` {#save-to-028826d5}

```cpp
vix::Result<std::uint64_t> save_to(
        std::string_view path);
```

Creates a new file, consumes the streamed body and returns bytes written. Existing destinations fail. On incomplete transfer the implementation attempts to close and remove the partial file.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L818)

### `set` {#set-3c643627}

```cpp
void set(std::string key, Json value);
```

Stores an owned JSON value in request-local context under the supplied key. It does not share the value between requests.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L922)

### `context` {#context-b3a99857}

```cpp
const Json *context(
        std::string_view key) const;
```

Returns a pointer to request-local JSON or `nullptr` when absent. The pointer is invalid after the request or context mutation invalidates it.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L976)

## Related

- [Usage and behavior](/docs/framework/request/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
