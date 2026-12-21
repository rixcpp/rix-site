---
title: Rix Framework 0.1.0 Released
description: The first published Rix Framework package, its initial application interface and its qualification boundaries.
route: /news/rix-framework-0-1-0/
published: 2026-12-21
category: Releases
author: Rix.cpp
order: 2
---
# Rix Framework 0.1.0 Released {#rix-framework-0-1-0-released}

Rix Framework 0.1.0 is published as [`rixcpp/rix`](https://registry.vixcpp.com/rixcpp/rix) in Vix Registry. The Registry recorded the package publication on December 19, 2026. It is a C++20 package for native HTTP and HTTPS applications. This first release establishes the application interface for routing requests, producing responses and setting explicit server resource policies.

## The initial application interface {#the-initial-application-interface}

Create a `rix::App`, register handlers and start an HTTP or HTTPS server. The initial [Framework documentation](/docs/) covers GET, POST, PUT, DELETE and OPTIONS routes, including named path parameters. Handlers can read headers, query parameters, JSON and request bodies, then return text, JSON or a constructed response. Middleware runs around request handling, and the documented validation facilities support checks on named parameters.

The application interface also includes streaming POST bodies, file responses and callbacks for completed response transfers. Server configuration controls connection admission, handler capacity, pending work, deadlines and message or streaming limits. A stop request participates in the application lifecycle; it does not guarantee that arbitrary blocked user code will finish. The [production guides](/docs/production/resource-limits/) describe what the limits count and where they apply.

Rix provides these web application abstractions on top of Vix. Vix owns the underlying Network, HTTP, TLS and Concurrency facilities. An application still owns its business rules, authentication, authorization, data storage and operational configuration.

## Add the package {#add-the-package}

In a configured native Vix project, acquire the package with:

```terminal
$ vix add rixcpp/rix
```

The [installation guide](/docs/getting-started/installation/) covers project prerequisites and exact version selection. The [first application guide](/docs/first-application/) provides a complete program and the build and run commands.

## Release boundaries {#release-boundaries}

The published package contains more interfaces than the initial application guide presents. The [API availability record](/docs/reference/availability/) identifies them without treating publication as behavioral qualification or production use. The [API reference](/docs/reference/) and [compatibility documentation](/docs/compatibility/) give the scope of the current release.

Version 0.1.0 does not establish a stable binary interface, a cross-version source compatibility promise, universal platform support or a security certification. Resource limits constrain defined parts of server operation; they do not set a total process memory ceiling. See the [known limitations](/docs/compatibility/limitations/) before choosing values or relying on a behavior in a production application.

The work after this first release includes deeper technical qualification, clearer contracts and continued documentation. Changes to the public interface need their own review and release record. The [source repository](https://github.com/rixcpp/rix) and [package page](https://registry.vixcpp.com/rixcpp/rix) remain the places to inspect the code and the distributed version.
