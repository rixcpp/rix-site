---
title: rix::Response
description: Builds the HTTP status, headers and body returned by an application handler.
route: /docs/reference/response/response/
version: 0.1.0
---
# rix::Response

Builds the HTTP status, headers and body returned by an application handler. `Response` owns prepared text or serialized JSON and can hold a file plan and completion callback.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Response.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L129)

Construction is distinct from transfer. `file` stores a path for later opening. `on_complete` runs only after the transfer path reports success; it is not a client application acknowledgment. Body-producing methods reject no-body statuses. Callback captures must remain alive until transfer or abandonment.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class Response
{
public:
    Response() = default;

    explicit Response(vix::http::Response value);

    Response &status(unsigned code);

    Response &created();

    Response &no_content();

    Response &not_modified();

    Response &header(
            std::string name,
            std::string value);

    Response &text(std::string_view value);

    Response &json(const Json &value);

    Response &file(
            std::string path,
            std::string content_type =
                "application/octet-stream");

    Response &on_complete(
            std::function<void()> callback);

    template <class Key, class Value, class... Rest>
        Response &json(
            Key &&key,
            Value &&value,
            Rest &&...rest);

    vix::http::Response take() &&;

    const FileBody *file_body() const noexcept;

    std::function<void()> take_completion() &&;

};
```

## Example

Inside a route handler or middleware callback with the named objects in scope:

```cpp
rix::Response response;
response.created().header("Cache-Control", "no-store");
response.json("created", true);
return response;
```

## Members

### `Response (overload 1)` {#response-57bf000b}

```cpp
Response() = default;
```

Constructs a response with default HTTP state.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L208)

### `Response (overload 2)` {#response-d12d9318}

```cpp
explicit Response(vix::http::Response value);
```

Constructs a Response from an existing Vix response.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L232)

### `status` {#status-43dcc7c4}

```cpp
Response &status(unsigned code);
```

Accepts status values 200 through 599; otherwise throws `std::invalid_argument`. Selecting 204, 205 or 304 clears an earlier body or file plan.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L273)

### `created` {#created-ebb7deec}

```cpp
Response &created();
```

Sets the response status to 201 Created.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L315)

### `no_content` {#no-content-ebb7deec}

```cpp
Response &no_content();
```

Sets the response status to 204 No Content.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L342)

### `not_modified` {#not-modified-ebb7deec}

```cpp
Response &not_modified();
```

Sets the response status to 304 Not Modified.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L374)

### `header` {#header-0fe26b3d}

```cpp
Response &header(
        std::string name,
        std::string value);
```

Adds or replaces a header by case-insensitive name. The response owns copied name and value strings.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L421)

### `text` {#text-aadcc0ff}

```cpp
Response &text(std::string_view value);
```

Copies bytes into the response and sets `Content-Type: text/plain; charset=utf-8`. Throws `std::logic_error` for a no-body status.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L491)

### `json (overload 1)` {#json-e45ad3e1}

```cpp
Response &json(const Json &value);
```

Serializes a JSON value into the response body.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L536)

### `file` {#file-0fe26b3d}

```cpp
Response &file(
        std::string path,
        std::string content_type =
            "application/octet-stream");
```

Stores a path and content type. The file is opened during transfer, so construction does not establish existence or successful delivery.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L589)

### `on_complete` {#on-complete-2b77ef03}

```cpp
Response &on_complete(
        std::function<void()> callback);
```

Stores a no-argument callback invoked after successful transfer completion. Failure or interruption can skip it; a callback exception is caught by the transfer path.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L799)

### `json (overload 2)` {#json-6660674b}

```cpp
template <class Key, class Value, class... Rest>
    Response &json(
        Key &&key,
        Value &&value,
        Rest &&...rest);
```

Constructs and configures a JSON object response.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L865)

### `take` {#take-d3bd2f6f}

```cpp
vix::http::Response take() &&;
```

Moves out the Vix HTTP response. Use only when the Rix response will no longer be modified.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L914)

### `file_body` {#file-body-c76950eb}

```cpp
const FileBody *file_body() const noexcept;
```

Returns a pointer to the optional file plan or null. The pointer borrows the `Response` and is invalid after its state is moved or destroyed.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L941)

### `take_completion` {#take-completion-e693177e}

```cpp
std::function<void()> take_completion() &&;
```

Moves out the stored completion callback. It does not invoke the callback.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L995)

## Related

- [Usage and behavior](/docs/framework/response/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
