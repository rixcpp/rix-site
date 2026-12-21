---
title: rix::csv::RowPredicate
description: Declarations and use of rix::csv::RowPredicate in CSV 0.1.0.
route: /libraries/csv/reference/types/rowpredicate/
---
# rix::csv::RowPredicate {#api-rix-csv-rowpredicate}

Satisfied by callables that accept a const Row& and return a bool-like type.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Public interface {#rowpredicate}

```cpp
template <typename F>
  concept RowPredicate =
      std::invocable<F, const Row &> &&
      std::convertible_to<std::invoke_result_t<F, const Row &>, bool>;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L76).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto accepts = [](const rix::csv::Row &row) { return !row.empty(); };
static_assert(rix::csv::RowPredicate<decltype(accepts)>);
```

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
