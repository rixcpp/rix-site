---
title: rix::csv::load_csv
description: Declarations and use of rix::csv::load_csv in CSV 0.1.0.
route: /libraries/csv/reference/functions/load-csv/
---
# rix::csv::load_csv {#api-rix-csv-load-csv}

Deprecated compatibility alias for load().

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Declarations {#declarations}

### `load_csv` {#load-csv}

```cpp
inline Table load_csv(
      const std::string &path,
      const Options &opt = {});
```

Parameters: `path` (`const std::string &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1897).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
