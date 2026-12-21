---
title: rix::Next
description: Synchronous continuation passed into a middleware call.
route: /docs/reference/router/next/
version: 0.1.0
---
# rix::Next

Synchronous continuation passed into a middleware call. Calling it invokes the next middleware or route handler and returns its response.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Router.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L134)

`Next::operator()` can be called once. A repeated call throws `std::logic_error`. Do not retain the `Next` object after middleware returns. It is noncopyable and nonmovable.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class Next final
{
public:
    explicit Next(std::function<Response()> action);

    Next(const Next &) = delete;

    Next &operator=(const Next &) = delete;

    Next(Next &&) = delete;

    Next &operator=(Next &&) = delete;

    Response operator()();

};
```

## Example

Inside a route handler or middleware callback with the named objects in scope:

```cpp
rix::Response response = next();
response.header("X-Example", "1");
return response;
```

## Members

### `Next (overload 1)` {#next-875276a2}

```cpp
explicit Next(std::function<Response()> action);
```

Constructs a middleware continuation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L147)

### `Next (overload 2)` {#next-6ec62f05}

```cpp
Next(const Next &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L153)

### `operator= (overload 1)` {#operator-ff8d6979}

```cpp
Next &operator=(const Next &) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L156)

### `Next (overload 3)` {#next-aaea3624}

```cpp
Next(Next &&) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L159)

### `operator= (overload 2)` {#operator-4e8a138a}

```cpp
Next &operator=(Next &&) = delete;
```

This operation is deleted; the type cannot be used through this copy or move operation.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L162)

### `operator()` {#operator-6bfe69ef}

```cpp
Response operator()();
```

Invokes the next middleware or handler once and returns its response. A second call throws `std::logic_error`.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L190)

## Related

- [Usage and behavior](/docs/framework/middleware/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
