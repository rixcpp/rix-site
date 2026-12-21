---
title: Vix Registry server built with Rix
description: How the public Vix Registry server source uses Rix Framework for its native C++ HTTP application.
route: /engineering/vix-registry/
---
# The Vix Registry server is built with Rix

The [Vix Registry](https://registry.vixcpp.com/) distributes packages for native Vix projects. Its [public server source](https://github.com/vixcpp/registry-server) is a C++ application built with Rix Framework. The server uses Rix for routes, requests, responses, middleware and HTTP or HTTPS application execution. The Registry's package protocol, authorization and storage rules are application code.

This account describes the public server implementation. The exact Framework revision in a currently deployed artifact has not been established. The public repository's manifest and lockfile identify a Registry consumer dependency; they do not prove that the same binary is serving live traffic.

## Request handling

The server constructs a [`rix::App`](/docs/reference/router/app/) and registers routes for package metadata, content, catalog queries, publication and account operations. It uses GET, POST, PUT, DELETE and OPTIONS interfaces from the established application subset. A streaming POST route receives package publication data incrementally through [`Request::read_body`](/docs/reference/request/request/#read-body-450dc266). Other handlers read route parameters, headers, query values and JSON data as appropriate. [Application middleware](/docs/reference/router/middleware/) runs around route handling.

A handler returns a [`rix::Response`](/docs/reference/response/response/) or another supported result adapted by `App`. The server sends metadata and catalog responses as JSON or text, and uses [file responses](/docs/reference/response/response/#file-0fe26b3d) for selected stored objects. A download response can register [`on_complete`](/docs/reference/response/response/#on-complete-2b77ef03) so the Registry records a completed transfer after the successful transfer path. That event does not prove that a remote application processed the package.

## Responsibilities outside Rix

The Registry application defines package identities, publication and lifecycle rules, authentication, authorization, signing, verification, catalog data and storage. Rix does not supply those policies. Vix provides the underlying Network, HTTP, TLS and Concurrency facilities used by Rix. The Registry frontend and other infrastructure are separate components.

The application configures its own limits and handles failures of package operations. Rix supplies server admission, handler and message-limit mechanisms; the Registry chooses values and applies additional limits for its protocol. Streaming avoids requiring the complete incoming publication body in one request buffer, but application processing and storage still consume resources. See [resource limits](/docs/production/resource-limits/) and [streaming](/docs/framework/streaming/).

## Source and qualification

The source links below show the relationships described above. They establish source use, not a live deployment revision or performance measurement.

- [Application setup and HTTPS execution](https://github.com/vixcpp/registry-server/blob/f7709754aece49e0014bcde7d5dd914cf8b550a0/src/main.cpp)
- [Routes, middleware and publication handling](https://github.com/vixcpp/registry-server/blob/f7709754aece49e0014bcde7d5dd914cf8b550a0/src/Registry.cpp)
- [File response and completion callback](https://github.com/vixcpp/registry-server/blob/f7709754aece49e0014bcde7d5dd914cf8b550a0/src/RegistryCatalog.cpp)
- [Application dependency manifest](https://github.com/vixcpp/registry-server/blob/f7709754aece49e0014bcde7d5dd914cf8b550a0/vix.toml) and [resolved lockfile](https://github.com/vixcpp/registry-server/blob/f7709754aece49e0014bcde7d5dd914cf8b550a0/vix.lock)
- [Server repository](https://github.com/vixcpp/registry-server)

The [platform qualification page](/docs/compatibility/qualification/) explains the local Rix validation scope. No request rate, memory, latency or uptime claim follows from this case study.
