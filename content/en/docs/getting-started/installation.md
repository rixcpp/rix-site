---
title: Install Rix Framework
description: Requirements, exact package acquisition and common setup failures for Rix Framework 0.1.0.
route: /docs/getting-started/installation/
version: 0.1.0
---
# Install Rix Framework

Rix Framework is a C++20 web application layer built on Vix's native HTTP, HTTPS, Network and Concurrency facilities. Native Vix projects acquire it as [`rixcpp/rix`](https://registry.vixcpp.com/rixcpp/rix). You need a [Vix Toolchain installation](https://www.vixcpp.com/downloads/) with its native SDK and a compiler capable of C++20. No CMake or Ninja setup is needed for the native Vix workflow shown here.

The Framework has been locally built and exercised on Linux x86-64 with GCC 13.3.0 and Vix 3.0.2. That result does not establish a minimum supported Vix version or the same behavior on every operating system and compiler. Check your intended environment before deployment. [Vix documentation](https://www.vixcpp.com/docs/) covers Toolchain installation and platform details.

## Acquire the package

From a native Vix project directory, run:

```terminal
$ vix add rixcpp/rix --version exact=0.1.0
Added rixcpp/rix@0.1.0
Exports rix, http, https
```

`vix add rixcpp/rix` also works and records a compatible version requirement. Use `--version exact=0.1.0` when the project must resolve this exact release. Keep the generated `vix.lock` with the project so builds resolve the selected package content. The Vix Registry provides the package; it does not replace the Vix SDK required by the native target.

The package exports `rix`, `http` and `https` as names for the same native target. A target using `<rix/rix.hpp>` needs an explicit package use in `vix.toml`:

```toml
[[targets.package-uses]]
package = 'rix'
target = 'rix'
visibility = 'private'
```

Add this block within the executable target to which it applies. The [first application](/docs/first-application/) gives the full project workflow. The [Vix manifest reference](https://www.vixcpp.com/docs/toolchain/manifests/vix-toml/) defines other target and dependency forms.

## Setup failures

| Symptom | Check |
| --- | --- |
| `vix` is not found | Install the Vix Toolchain and verify `vix --version`. |
| `vix add` rejects a version | The format-1 CLI expects `--version exact=0.1.0` or `compatible=0.1.0`, not `--version =0.1.0`. |
| `<rix/rix.hpp>` cannot be found during compilation | Check the executable's `[[targets.package-uses]]` entry and the package alias. Adding a package requirement alone does not attach its target to every executable. |
| Package resolution fails | Check Registry access and the configured Vix Registry trust and network settings. Do not bypass package verification to make a build pass. |
| The application cannot bind | Check the numeric bind address, port availability and host permissions. `run` reports start failures through `vix::Result`. |

The 0.1.0 package contains additional APIs outside the initial documented application subset. Their package presence is separate from an approved behavioral or compatibility guarantee.

For exact declarations, see [compatibility](/docs/compatibility/).
