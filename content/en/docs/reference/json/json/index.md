---
title: rix::Json
description: Alias for the nlohmann JSON value type used by Rix request and response operations.
route: /docs/reference/json/json/
version: 0.1.0
---
# rix::Json

Alias for the nlohmann JSON value type used by Rix request and response operations. Rix does not define a separate JSON value model.

Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.

**Header:** `<rix/Json.hpp>` · [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Json.hpp#L96)

This alias owns JSON values according to the upstream library. `Request::json_body()` returns an owned optional value; `Response::json()` serializes it. Consult the upstream JSON reference for the full value API and exception behavior.

## Example

In application code:

```cpp
rix::Json document = rix::Json::object();
document["ok"] = true;
```

## Declarations

### `Json` {#json}

```cpp
using Json = nlohmann::json;
```

JSON value type used by Rix.

[Declaration source](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Json.hpp#L96)

The [upstream nlohmann JSON reference](https://json.nlohmann.me/api/basic_json/) documents the underlying value API.

## Related

- [Usage and behavior](/docs/framework/json/)
- [Compatibility](/docs/compatibility/)
- [Specification status](/docs/specifications/)
