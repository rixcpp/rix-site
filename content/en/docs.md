---
title: Framework documentation
description: Install Rix Framework 0.1.0 and use its application, server and resource interfaces.
route: /docs/
version: 0.1.0
---
# Framework documentation

Rix Framework provides C++ application routing, request and response handling, middleware and HTTP or HTTPS server execution on [Vix.cpp](https://www.vixcpp.com/). This documentation covers the established application interface available in `rixcpp/rix` 0.1.0. The package also contains newer interfaces outside this initial documentation scope. Availability in a package is not a compatibility or production guarantee.

## Start an application

1. [Install the Framework](/docs/getting-started/installation/) through the Vix Registry.
2. [Build and run a first application](/docs/first-application/).
3. [Organize a native Vix project](/docs/getting-started/project-structure/) when the application grows.

## Use the Framework

- [Application and handlers](/docs/framework/application/) explains route registration and execution.
- [Routing](/docs/framework/routing/) covers supported methods, path parameters and matching.
- [Requests](/docs/framework/request/), [request bodies](/docs/framework/request-body/), [responses](/docs/framework/response/) and [JSON](/docs/framework/json/) describe the exchange interface.
- [Middleware](/docs/framework/middleware/), [validation](/docs/framework/validation/), [streaming](/docs/framework/streaming/) and [file responses](/docs/framework/file-responses/) cover focused workflows.
- [Error handling](/docs/framework/error-handling/) and [server lifecycle](/docs/framework/server-lifecycle/) cover failure and shutdown.

## Operate and secure a service

Read the [execution model](/docs/architecture/execution-model/) before sharing mutable state between handlers. Use [production configuration](/docs/production/configuration/) and [resource limits](/docs/production/resource-limits/) to select bounds for a workload. The [security model](/docs/security/security-model/) identifies the application, Rix, Vix and deployment boundaries.

The [API reference](/docs/reference/) gives exact declarations and addressable members for the initial application interfaces and separately identifies lower-level published servers. The [availability record](/docs/reference/availability/) lists other published identities outside the initial guide perimeter. [Release behavior and specification status](/docs/specifications/) explain the current contract boundary; no cross-version normative specification has been approved. See [compatibility](/docs/compatibility/) and [limitations](/docs/compatibility/limitations/) when evaluating an upgrade or deployment.
