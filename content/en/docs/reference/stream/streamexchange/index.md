---
title: rix::StreamExchange
description: Represents a streaming HTTP exchange for the lower-level `StreamingHandler` interface.
route: /docs/reference/stream/streamexchange/
version: 0.1.0
---
# rix::StreamExchange

Represents a streaming HTTP exchange for the lower-level `StreamingHandler` interface. It coordinates incremental request reads and response writes through Vix HTTP.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Stream.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L187)

The exchange is valid only while its handler runs. Read buffers belong to the caller until `read_body` returns; writes copy one bounded chunk before transmission. A failed result or cancellation must be handled before continuing. `Request::read_body` is the application-level streaming access used by `App::stream_post`.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class StreamExchange final
{
public:
    StreamExchange(
            vix::network::Provider &provider,
            std::shared_ptr<
                vix::http::PersistentServerSession>
                session,
            vix::CancellationToken cancellation,
            vix::Deadline deadline,
            std::size_t max_chunk_bytes,
            bool close_after_response);

    StreamExchange(const StreamExchange &) = delete;

    StreamExchange &operator=(
            const StreamExchange &) = delete;

    vix::Result<vix::http::StreamBodyChunk>
        read_body(std::span<std::byte> buffer);

    vix::Result<void> begin_response(
            const vix::http::Response &head,
            std::optional<std::uint64_t> body_length);

    vix::Result<void> write_body(
            std::span<const std::byte> body);

    vix::Result<void> finish_response();

    bool finished() const noexcept;

    bool request_complete() const noexcept;

    std::size_t chunk_limit() const noexcept;

};
```

## Example

Inside a lower-level streaming callback with the exchange supplied by the server:

```cpp
std::array<std::byte, 8192> buffer{};
auto part = exchange.read_body(buffer);
if (!part)
{
    return part.error();
}
```

## Members

### `StreamExchange (overload 1)` {#streamexchange-dd0892dd}

```cpp
StreamExchange(
        vix::network::Provider &provider,
        std::shared_ptr<
            vix::http::PersistentServerSession>
            session,
        vix::CancellationToken cancellation,
        vix::Deadline deadline,
        std::size_t max_chunk_bytes,
        bool close_after_response);
```

Constructs a streaming HTTP exchange.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L235)

### `StreamExchange (overload 2)` {#streamexchange-924b02d6}

```cpp
StreamExchange(const StreamExchange &) = delete;
```

Disables copy construction.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L254)

### `operator=` {#operator-e3d25de7}

```cpp
StreamExchange &operator=(
        const StreamExchange &) = delete;
```

Disables copy assignment.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L263)

### `read_body` {#read-body-450dc266}

```cpp
vix::Result<vix::http::StreamBodyChunk>
    read_body(std::span<std::byte> buffer);
```

Reads into caller-owned storage. A failed Vix result can represent interruption, transport failure or a limit; inspect before using the returned chunk.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L352)

### `begin_response` {#begin-response-61ca1922}

```cpp
vix::Result<void> begin_response(
        const vix::http::Response &head,
        std::optional<std::uint64_t> body_length);
```

Begins transmission of a streaming HTTP response.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L416)

### `write_body` {#write-body-586396f9}

```cpp
vix::Result<void> write_body(
        std::span<const std::byte> body);
```

Copies one bounded chunk before transmission. Do not assume a successful call proves remote application consumption.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L485)

### `finish_response` {#finish-response-38dec6f4}

```cpp
vix::Result<void> finish_response();
```

Completes response framing. It can fail if the transfer is interrupted or the exchange state is invalid.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L533)

### `finished` {#finished-6d2024f6}

```cpp
bool finished() const noexcept;
```

Reports whether the response is finished.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L557)

### `request_complete` {#request-complete-6d2024f6}

```cpp
bool request_complete() const noexcept;
```

Reports whether the request body is complete.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L581)

### `chunk_limit` {#chunk-limit-7c9c1192}

```cpp
std::size_t chunk_limit() const noexcept;
```

Returns the maximum streaming chunk size.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L607)

## Related

- [Usage and behavior](/docs/framework/streaming/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
