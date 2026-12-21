---
title: Framework versions and compatibility
description: Package version, source and binary compatibility, dependencies and upgrade boundaries for Rix Framework.
route: /docs/compatibility/
version: 0.1.0
---
# Framework versions and compatibility

The current published Framework package is [`rixcpp/rix` 0.1.0](https://registry.vixcpp.com/rixcpp/rix). The package version identifies a distribution; a Git revision identifies source. A consuming project's lockfile identifies its resolved dependency. These identifiers can differ. The Rix 0.1.0 package contains interfaces introduced after the revision selected by the public Vix Registry server source.

Use `vix add rixcpp/rix --version exact=0.1.0` in a native Vix project to select this release, then retain `vix.toml` and the resolved `vix.lock` with the application. See [installation](/docs/getting-started/installation/) and the [Vix manifest documentation](https://www.vixcpp.com/docs/).

## Source compatibility

No formal source compatibility guarantee has been approved for subsequent 0.1.x or other releases. Changed names, signatures, overload resolution, defaults, ownership, errors or behavior can require application changes. Pin a version and review release notes and migration guidance before upgrading. The [0.1.0 reference](/docs/reference/) describes this package, including [published additions outside the initial guide perimeter](/docs/reference/availability/).

## Binary compatibility

The published package is consumed as source through the Vix toolchain. No stable C++ ABI is promised across Rix versions, compilers, standard libraries, build modes or SDK revisions. Rebuild the application and its dependency graph together; do not assume separately compiled C++ objects can be exchanged between arbitrary toolchains.

## Dependencies and language level

Rix requires C++20 in its package manifest. The published package exports the Rix target with HTTP and HTTPS SDK interfaces. Its implementation uses Vix Concurrency and Files, and its JSON alias exposes the packaged nlohmann JSON type. These are distinct ownership boundaries. No broad Vix version range has been qualified by the available evidence; use the resolved lockfile and test your selected toolchain. See [platform qualification](/docs/compatibility/qualification/).

## Feature and documentation status

An interface can be present in the package without belonging to the initial application guide perimeter or having production evidence. The [availability record](/docs/reference/availability/) names those interfaces. The [reference](/docs/reference/) separates application interfaces from lower-level published servers. A passing local test does not establish a compatibility policy, production qualification or security review.

| Interface group | In 0.1.0 package | Initial guides | Registry source use | Cross-version promise |
| --- | --- | --- | --- | --- |
| `App`, request, response, middleware and core configuration | Yes | Yes | Selected operations | None approved |
| Lower-level sequential and concurrent servers | Yes | Reference only | No direct application use established | None approved |
| Route groups, additional methods, error handlers, CORS, cookies and advanced validation | Yes | No | No use established | None approved |
| Multipart and Server-Sent Events | Yes, explicitly marked experimental in their headers | No | No use established | None approved |
| Vix result, transport, HTTP and TLS interfaces | External dependencies | Linked where needed | Used through Rix and application code | Governed by their owners |

The Registry column describes the public source. It does not identify a live artifact revision.

## Upgrades and deprecation

There is no approved general deprecation window or migration timetable for future releases. Before upgrading, compare published headers and release notes, rebuild complete consumers, run their tests and review changed behavior. Documentation for future versions should retain version-specific availability and migration notes rather than rewriting 0.1.0 claims as if they applied to every release.

- [Qualification and security evidence](/docs/compatibility/qualification/)
- [Known limitations](/docs/compatibility/limitations/)
- [Current-release behavior](/docs/specifications/)
