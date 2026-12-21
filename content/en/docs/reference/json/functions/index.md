---
title: rix::json
description: Convenience overloads construct a `rix::Json` object.
route: /docs/reference/json/functions/
version: 0.1.0
---
# rix::json

Convenience overloads construct a `rix::Json` object. The no-argument overload returns an empty object; the template accepts alternating key and value arguments.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Json.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Json.hpp#L126)

`rix::Json` is an alias of the packaged nlohmann JSON type. Allocation, conversion and serialization behavior belong to that implementation. Supply keys convertible to strings and values accepted by the JSON library.

## Example

In application code:

```cpp
rix::Json empty = rix::json();
rix::Json result = rix::json("ok", true, "count", 3);
```

## Declarations

### `json (overload 1)` {#json-8edb4787}

```cpp
inline Json json();
```

Creates an empty JSON object.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Json.hpp#L126)

### `json (overload 2)` {#json-c7e97c61}

```cpp
template <class Key, class Value, class... Rest>
  Json json(
      Key &&key,
      Value &&value,
      Rest &&...rest);
```

Constructs a JSON object from key-value pairs.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Json.hpp#L298)

## Related

- [Usage and behavior](/docs/framework/json/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
