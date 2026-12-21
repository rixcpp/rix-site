---
title: rix::csv::InputStreamLike
description: Declarations and use of rix::csv::InputStreamLike in CSV 0.1.0.
route: /libraries/csv/reference/types/inputstreamlike/
---
# rix::csv::InputStreamLike {#api-rix-csv-inputstreamlike}

Satisfied by types that model std::basic_istream<char>.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Public interface {#inputstreamlike}

```cpp
template <typename T>
  concept InputStreamLike =
      std::derived_from<std::remove_cvref_t<T>, std::basic_istream<char>>;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L71).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
static_assert(rix::csv::InputStreamLike<std::istream>);
```

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
