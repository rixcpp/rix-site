---
title: Structure a Rix project
description: Native Vix manifest, source layout, package target and build workflow for a Rix application.
route: /docs/getting-started/project-structure/
version: 0.1.0
---
# Structure a Rix project

A single source file is enough to experiment. `vix new hello-rix` creates a native C++20 project with `vix.toml` and `src/main.cpp`. Add `rixcpp/rix` to its package requirements and attach the `rix` export to the executable that includes Rix headers.

This complete manifest describes one executable after an exact 0.1.0 package acquisition:

```toml
format = 1

[project]
name = 'hello-rix'
cxx-standard = 'c++20'

[[packages]]
alias = 'rix'
name = 'rix'
publisher = 'rixcpp'
registry = 'vix'
source = 'registry'

    [packages.requirement]
    exact = '0.1.0'

[[targets]]
name = 'hello-rix'
kind = 'executable'
sources = ['src/main.cpp']

    [[targets.package-uses]]
    package = 'rix'
    target = 'rix'
    visibility = 'private'
```

The native toolchain accepts this structure and resolves the `rix` target from the published package. `vix add` writes the package requirement for you; edit the target use only when the executable needs it. Run `vix build hello-rix` to compile and `vix run hello-rix` to build if necessary and execute. Vix writes the resolved package identity to `vix.lock`; commit that lockfile according to your project's dependency policy.

When the application grows, add ordinary C++ translation units and list them in `sources`. Separate application configuration, route registration and business logic where doing so improves ownership and review. Rix does not require MVC, controller classes, a particular directory layout or a database. The `App` must outlive active handler execution, and objects captured by route handlers must remain alive for as long as the route can run. See [resource ownership](/docs/architecture/resource-ownership/).

Use configuration appropriate to the deployment environment rather than baking secrets or private keys into source files. The [Vix manifest reference](https://www.vixcpp.com/docs/toolchain/manifests/vix-toml/) owns the complete `vix.toml` syntax; the [production configuration guide](/docs/production/configuration/) covers Rix server fields.

For exact declarations, see [compatibility](/docs/compatibility/).
