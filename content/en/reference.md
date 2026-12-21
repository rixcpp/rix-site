---
title: Rix Framework API reference
description: Public interfaces distributed with Rix Framework 0.1.0, with version and qualification boundaries.
route: /docs/reference/
version: 0.1.0
---
# Rix Framework API reference

This reference covers the application interfaces in the published `rixcpp/rix` 0.1.0 package. It also identifies lower-level server interfaces that are available in the package but are not directly used by the Vix Registry application. Availability is not a cross-version compatibility commitment.

The [availability record](/docs/reference/availability/) lists published additions outside the initial Framework guide perimeter. The [compatibility pages](/docs/compatibility/) explain the evidence and limits of qualification.

## Namespace {#namespace-rix}

The Rix-owned interfaces below are in namespace `rix`. [Namespace declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L24). The `rix::Json` alias names an externally provided nlohmann JSON value type. Types under `vix` belong to Vix; see [Vix documentation](https://www.vixcpp.com/docs/).

## Application interfaces

- [`rix::App`](/docs/reference/router/app/): routes, middleware, HTTP and HTTPS execution.
- [`rix::Request`](/docs/reference/request/request/): request data and streaming access.
- [`rix::Response`](/docs/reference/response/response/): status, headers, bodies, files and completion callback.
- [`rix::Response::FileBody`](/docs/reference/response/filebody/): planned file transfer.
- [`rix::Middleware`](/docs/reference/router/middleware/) and [`rix::Next`](/docs/reference/router/next/): synchronous middleware composition.
- [`rix::Validation`](/docs/reference/validation/validation/): request checks and failure response.
- [`rix::Json`](/docs/reference/json/json/) and [`rix::json`](/docs/reference/json/functions/): JSON value alias and construction functions.

## Configuration and server state

- [`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/): listener, request and execution limits.
- [`rix::ServerStats`](/docs/reference/server/serverstats/) and [`rix::ServerLifecycle`](/docs/reference/server/serverlifecycle/): serving observations.
- [Rix server error identities](/docs/reference/server/errors/): six Rix-owned identities carried by Vix results.

## Lower-level server interfaces

These interfaces are published and referenceable. Direct Registry application use has not been established.

- [`rix::HttpServer`](/docs/reference/server/httpserver/) and [`rix::HttpsServer`](/docs/reference/httpsserver/httpsserver/): sequential serving.
- [`rix::HttpConcurrentServer`](/docs/reference/server/httpconcurrentserver/) and [`rix::HttpsConcurrentServer`](/docs/reference/httpsserver/httpsconcurrentserver/): concurrent serving.
- [`rix::Handler`](/docs/reference/server/handler/) and [`rix::ConcurrentHandler`](/docs/reference/server/concurrenthandler/): Vix HTTP handler signatures.
- [`rix::StreamExchange`](/docs/reference/stream/streamexchange/) and [`rix::StreamingHandler`](/docs/reference/stream/streaminghandler/): lower-level streaming.

## Headers

The published package has these 15 public headers. Including a header does not make every reachable declaration part of the initial application guide perimeter.

| Header | Published source |
| --- | --- |
| `<rix/Cookies.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp) |
| `<rix/Cors.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp) |
| `<rix/Errors.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp) |
| `<rix/HttpsServer.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/HttpsServer.hpp) |
| `<rix/Json.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Json.hpp) |
| `<rix/Multipart.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp) |
| `<rix/Request.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp) |
| `<rix/Response.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp) |
| `<rix/Router.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp) |
| `<rix/Server.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Server.hpp) |
| `<rix/Sse.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp) |
| `<rix/Stream.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp) |
| `<rix/Validation.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp) |
| `<rix/ValidationRules.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp) |
| `<rix/rix.hpp>` | [Declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/rix.hpp) |

## Related

- [Current-release behavior and specification status](/docs/specifications/)
- [Version and compatibility](/docs/compatibility/)
- [Known limitations](/docs/compatibility/limitations/)
