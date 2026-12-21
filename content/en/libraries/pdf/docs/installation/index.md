---
title: PDF: Install PDF
description: Install the independent PDF 0.1.0 package in a C++20 Vix project.
route: /libraries/pdf/docs/installation/
---
# Install PDF {#install-pdf}

`rixcpp/pdf` is a C++20 static library distributed through the [Vix Registry](https://registry.vixcpp.com/rixcpp/pdf). It does not depend on Rix Framework, Vix Standard, Network, HTTP or TLS. The published package exports the `pdf` target and is MIT licensed.

Install the [Vix Toolchain](https://www.vixcpp.com/downloads/) first. A C++20 compiler supported by that toolchain is required. This documentation covers a Linux x86-64 build with Clang 17; other platform combinations require separate validation.

```terminal
$ vix new pdf-example
$ cd pdf-example
$ vix add rixcpp/pdf --version exact=0.1.0
$ vix build
```

The command adds a package use for target `pdf` to `vix.toml`. Keep `vix.lock` with an application to preserve the resolved artifact. The package version is 0.1.0; a repository checkout or tag alone does not identify the bytes resolved by the Registry. See the [Vix project documentation](https://www.vixcpp.com/docs/) for manifest and lockfile details.

Include `<rix/pdf.hpp>` in application code. The [first document](/libraries/pdf/docs/getting-started/) shows a complete program. Standard C++ consumers may link the native target through their build system, but the tested acquisition workflow here is Vix.
