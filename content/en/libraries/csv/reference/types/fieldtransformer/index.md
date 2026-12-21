---
title: rix::csv::FieldTransformer
description: Declarations and use of rix::csv::FieldTransformer in CSV 0.1.0.
route: /libraries/csv/reference/types/fieldtransformer/
---
# rix::csv::FieldTransformer {#api-rix-csv-fieldtransformer}

Satisfied by callables that accept a std::string& (in-place field mutator).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Public interface {#fieldtransformer}

```cpp
template <typename F>
  concept FieldTransformer = std::invocable<F, std::string &>;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L82).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto change = [](std::string &field) { field += "!"; };
static_assert(rix::csv::FieldTransformer<decltype(change)>);
```

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
