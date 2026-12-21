---
title: rix::csv::transform_fields
description: Declarations and use of rix::csv::transform_fields in CSV 0.1.0.
route: /libraries/csv/reference/functions/transform-fields/
---
# rix::csv::transform_fields {#api-rix-csv-transform-fields}

Apply xform to every field in a *copy* of table and return the transformed copy.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto changed = rix::csv::transform_fields(table, [](std::string &field)
{
    field += "!";
});
```

## Declarations {#declarations}

### `transform_fields` {#transform-fields}

```cpp
template <FieldTransformer Xform>
  [[nodiscard]] inline Table transform_fields(Table table, Xform &&xform);
```

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1613).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
