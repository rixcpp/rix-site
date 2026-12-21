---
title: rix::csv::vstack
description: Declarations and use of rix::csv::vstack in CSV 0.1.0.
route: /libraries/csv/reference/functions/vstack/
---
# rix::csv::vstack {#api-rix-csv-vstack}

Vertically concatenate two Tables (append rows of b onto a).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto combined = rix::csv::vstack(first, second);
```

## Declarations {#declarations}

### `vstack` {#vstack}

```cpp
inline Table vstack(Table a, const Table &b);
```

Parameters: `a` (`Table`), `b` (`const Table &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1655).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
