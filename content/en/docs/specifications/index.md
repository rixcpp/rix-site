---
title: Specification status and release behavior
description: Rix Framework 0.1.0 behavior, specification status and ownership boundaries.
route: /docs/specifications/
version: 0.1.0
---
# Specification status and release behavior

Rix 0.1.0 has no separately approved, cross-version normative specification. Its published declarations and documented behavior describe this release. They do not promise that an implementation detail, scheduling choice or observed result will remain the same in a later release.

Use the [API reference](/docs/reference/) for exact declarations, the [Framework guides](/docs/framework/application/) for use, and [compatibility](/docs/compatibility/) for upgrade boundaries. The sections below identify the behavior relevant to the current release and where responsibility passes to Vix or application code. An individual test does not establish behavior for every input, platform or failure stage.

## Application model {#application-model}

[`rix::App`](/docs/reference/router/app/) holds routes, middleware and a copy of server configuration. Register handlers before calling `run` or `run_https`. Those calls start serving and block until serving ends or fails; their results carry [`ServerStats`](/docs/reference/server/serverstats/) or a Vix error. [`stop`](/docs/reference/router/app/#stop-f09888be) requests cancellation. Keep the `App` and handler captures alive until serving returns. See [application and lifecycle](/docs/framework/application/).

## Routing {#routing}

The initial application interface registers GET, POST, PUT, DELETE and OPTIONS routes, plus streaming POST. A route can contain named path segments. Rix selects a registered handler and supplies captured text through [`Request::param`](/docs/reference/request/request/). This release rejects ambiguous same-method registrations and favors more literal matching segments in its matcher. Malformed paths, trailing slashes, method mismatch and the later method-negotiation additions do not have an approved cross-version routing contract. See [routing](/docs/framework/routing/).

## Requests {#requests}

[`Request`](/docs/reference/request/request/) is a handler-scoped view of the current exchange. Path, query, header and buffered-body accessors return borrowed views. Copy data that must outlive the handler. Missing and present-empty values can be indistinguishable through the convenience accessors. JSON parsing yields an owned optional value; a parsed value still needs application validation. Streaming routes read through the exchange rather than exposing a fully buffered body. See [request lifecycle](/docs/architecture/request-lifecycle/).

## Responses {#responses}

[`Response`](/docs/reference/response/response/) prepares status, headers and body. Text and JSON are stored or serialized before transfer; a file response stores a path that is opened later. Construction does not prove that the client received the response. A completion callback applies to the successful transfer path; interruption or failure can prevent invocation, and transfer completion is not acknowledgment by a remote application. See [response](/docs/framework/response/).

## Middleware {#middleware}

Application and route middleware use [`Middleware`](/docs/reference/router/middleware/) and a synchronous [`Next`](/docs/reference/router/next/) continuation. Calling `next()` continues dispatch once; returning without it short-circuits. A second call throws `std::logic_error`. Mutable state captured by middleware needs application synchronization when requests run concurrently. See [middleware](/docs/framework/middleware/).

## Execution and concurrency {#execution-and-concurrency}

`App` uses concurrent servers backed by Vix Network and Concurrency. Connection admission, worker execution and pending handler work are distinct capacities. A blocking handler occupies a worker until it returns; a deadline cannot forcibly unwind arbitrary user code. The lower-level sequential servers have a different serving model. Rix does not define fairness or universal thread safety for application objects. See [execution model](/docs/architecture/execution-model/) and [concurrency](/docs/architecture/concurrency/).

## Resource management {#resource-management}

[`ServerConfig`](/docs/reference/server/serverconfig/) and [`ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/) specify listener, Vix HTTP message, connection, worker, pending-work and streaming limits. Enforcement occurs at different stages. Some failures terminate an exchange before an HTTP response can be sent. The logical reserved-message budget is admission accounting, not a process RSS ceiling. See [resource limits](/docs/production/resource-limits/).

## Errors {#errors}

Rix declares [six server error identities](/docs/reference/server/errors/) carried by `vix::Result`. Vix Network, HTTP, TLS, Files and Concurrency can produce their own errors. Application handlers can generate HTTP error responses; selected uncaught handler exceptions are converted to 500 while a connection remains suitable for a response. A transport failure after partial transfer cannot necessarily be represented as an HTTP response. See [error handling](/docs/framework/error-handling/).

## Streaming {#streaming}

Streaming POST handlers consume body chunks through [`Request::read_body`](/docs/reference/request/request/#read-body-450dc266) or [`save_to`](/docs/reference/request/request/#save-to-028826d5). A short read does not imply end-of-input; inspect the returned end indicator. Buffers supplied to reads belong to the caller. The configured total and chunk limits apply, and disconnection or cancellation can end transfer early. Lower-level [`StreamExchange`](/docs/reference/stream/streamexchange/) has its own response framing operations. See [streaming](/docs/framework/streaming/).

## Server lifecycle {#server-lifecycle}

Server startup validates configuration and binds a listener. Serving can end through an error, a stop request or listener retirement. `App::stop` requests cancellation and waits up to its specified period; a timeout does not force a blocked handler to finish. Lower-level concurrent servers also expose a grace-period operation. An accepted stop request and a completed shutdown are distinct events. See [shutdown](/docs/production/graceful-shutdown/).

## HTTP and TLS boundaries {#http-and-tls-boundaries}

Rix supplies application routing, request and response adaptation, and server policy. Vix owns the underlying HTTP parsing, network transport, concurrency facilities and TLS integration. TLS success does not authenticate an application user or authorize an operation. Consult [Vix documentation](https://www.vixcpp.com/docs/) for the underlying APIs and [Rix security model](/docs/security/security-model/) for application responsibilities.

[HTTP semantics (RFC 9110)](https://www.rfc-editor.org/info/rfc9110/) and [TLS 1.3 (RFC 9846)](https://www.rfc-editor.org/info/rfc9846/) describe protocol requirements. They are not Rix application contracts, and linking them does not claim full protocol conformance for every Rix or Vix configuration.

## Future specifications {#future-specifications}

A future normative specification requires an intentional approved contract and defined version, platform and failure scope. Until then, use the 0.1.0 reference and guides as release-scoped documentation. Later releases can publish separate behavior or migration notes without retroactively changing what this page claims for 0.1.0.
