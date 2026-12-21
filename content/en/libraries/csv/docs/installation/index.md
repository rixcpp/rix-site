---
title: CSV: Install CSV
description: Install the independent header-only CSV 0.1.0 package in a C++20 project.
route: /libraries/csv/docs/installation/
---
# Install CSV {#install-csv}

`rixcpp/csv` is a header-only C++20 library distributed through the [Vix Registry](https://registry.vixcpp.com/rixcpp/csv). It exports target `csv` and is MIT licensed. Package acquisition uses Vix; the header itself does not depend on Vix Standard, Rix Framework, PDF, Network, HTTP or TLS.

```terminal
$ vix new csv-example
$ cd csv-example
$ vix add rixcpp/csv --version exact=0.1.0
$ vix build
```

Include `<rix/csv.hpp>`. A C++20 compiler and standard library are required. This documentation covers Linux x86-64 with Clang 17; other compilers and platforms require separate validation. Keep `vix.lock` in applications that need a reproducible package resolution. See the [Vix project documentation](https://www.vixcpp.com/docs/) for manifest details.

The Registry package is version **0.1.0**, while its installed header's `version()` and macros report **2.0.0**. These labels disagree. Use the package version and lockfile to identify the acquired artifact; do not use the header string as the package identity. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).
