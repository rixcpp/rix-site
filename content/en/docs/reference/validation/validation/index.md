---
title: rix::Validation
description: Fluent validator for a borrowed `Request`.
route: /docs/reference/validation/validation/
version: 0.1.0
---
# rix::Validation

Fluent validator for a borrowed `Request`. The initial reference covers object, required-field, string, integer, boolean, parameter and query checks plus `value()` and `error()`.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Validation.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L153)

Validation retains the first failure. Body checks parse JSON lazily and require an object. The validator borrows its `Request` and owns parsed JSON and diagnostics. Text checks use C character classification; they do not validate arbitrary Unicode identifiers or authorize an operation.

## Public interface

The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.

```cpp
class Validation final
{
public:
    explicit Validation(const Request &request);

    Validation &body_object();

    Validation &required(std::string_view field);

    Validation &string(
            std::string_view field,
            std::size_t minimum = 0,
            std::size_t maximum = 65536);

    Validation &integer(
            std::string_view field,
            std::int64_t minimum =
                std::numeric_limits<std::int64_t>::min(),
            std::int64_t maximum =
                std::numeric_limits<std::int64_t>::max());

    Validation &boolean(std::string_view field);

    Validation &param(
            std::string_view name,
            std::size_t minimum = 1,
            std::size_t maximum = 128);

    Validation &query(
            std::string_view name,
            std::size_t minimum = 1,
            std::size_t maximum = 128);

    const Json &value() const noexcept;

    std::optional<Response> error() const;

};
```

## Example

Inside a route handler or middleware callback with the named objects in scope:

```cpp
rix::Validation validation{request};
validation.body_object().required("name").string("name", 1, 80);
if (auto error = validation.error())
{
    return std::move(*error);
}
```

## Members

### `Validation` {#validation-020e0149}

```cpp
explicit Validation(const Request &request);
```

Constructs a validator for an HTTP request.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L177)

### `body_object` {#body-object-3581c5de}

```cpp
Validation &body_object();
```

Requires the request body to be a JSON object.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L226)

### `required` {#required-1bd829ff}

```cpp
Validation &required(std::string_view field);
```

Requires a named field in the JSON object.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L281)

### `string` {#string-670d54c3}

```cpp
Validation &string(
        std::string_view field,
        std::size_t minimum = 0,
        std::size_t maximum = 65536);
```

Validates a required JSON string field.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L341)

### `integer` {#integer-e3293bad}

```cpp
Validation &integer(
        std::string_view field,
        std::int64_t minimum =
            std::numeric_limits<std::int64_t>::min(),
        std::int64_t maximum =
            std::numeric_limits<std::int64_t>::max());
```

Validates a required JSON integer field.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L421)

### `boolean` {#boolean-1bd829ff}

```cpp
Validation &boolean(std::string_view field);
```

Validates a required JSON boolean field.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L493)

### `param` {#param-670d54c3}

```cpp
Validation &param(
        std::string_view name,
        std::size_t minimum = 1,
        std::size_t maximum = 128);
```

Validates a named route parameter as a text token.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L555)

### `query` {#query-670d54c3}

```cpp
Validation &query(
        std::string_view name,
        std::size_t minimum = 1,
        std::size_t maximum = 128);
```

Validates a named query parameter as a text token.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L614)

### `value` {#value-0f5379a0}

```cpp
const Json &value() const noexcept;
```

Borrows the validator-owned parsed JSON; use after a successful body check while the validator remains alive.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L658)

### `error` {#error-e6abbe63}

```cpp
std::optional<Response> error() const;
```

Returns no response when validation passed, or an HTTP 400 JSON response describing the first failure. The application must return it explicitly.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L789)

## Related

- [Usage and behavior](/docs/framework/validation/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
