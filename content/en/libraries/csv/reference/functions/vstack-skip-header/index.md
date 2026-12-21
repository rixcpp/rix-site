---
title: rix::csv::vstack_skip_header
description: Declarations and use of rix::csv::vstack_skip_header in CSV 0.1.0.
route: /libraries/csv/reference/functions/vstack-skip-header/
---
# rix::csv::vstack_skip_header {#api-rix-csv-vstack-skip-header}

Concatenate two Tables, discarding the header row of b.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto combined = rix::csv::vstack_skip_header(first, second);
```

## Declarations {#declarations}

### `vstack_skip_header` {#vstack-skip-header}

```cpp
inline Table vstack_skip_header(Table a, const Table &b);
```

Parameters: `a` (`Table`), `b` (`const Table &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1669).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
