---
title: rix::csv::save_csv
description: Declarations and use of rix::csv::save_csv in CSV 0.1.0.
route: /libraries/csv/reference/functions/save-csv/
---
# rix::csv::save_csv {#api-rix-csv-save-csv}

Deprecated compatibility alias for save().

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Declarations {#declarations}

### `save_csv` {#save-csv}

```cpp
inline void save_csv(const std::string &path,
                       const Table &table,
                       const WriteOptions &opt = {});
```

Parameters: `path` (`const std::string &`), `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1906).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
