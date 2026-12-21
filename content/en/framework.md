---
title: Rix Framework
description: Build native C++ web applications with routing, requests, responses, middleware and bounded server execution.
route: /framework/
---
# Rix Framework

Rix is a C++20 framework for HTTP applications. It provides an application layer for routes, request handling, responses and middleware. Vix.cpp supplies the underlying native communication, concurrency and resource management facilities.

[Build your first application](/docs/first-application/) · [Read Framework documentation](/docs/)

## Application structure

Register a route on `rix::App`, then start the server. Handlers can return text, JSON or a `rix::Response`. Routes can read named URL parameters, query values, headers and request bodies.

```cpp
app.get("/packages/{name}", [](const rix::Request &request) {
    return rix::json("name", request.param("name"));
});
```

This fragment assumes an existing `rix::App app`. A [complete, tested program](/docs/first-application/) includes package setup, server startup and error handling.

## Web application tools

| Interface | Use |
| --- | --- |
| `rix::App` | Register GET, POST, PUT, DELETE and OPTIONS routes; run an HTTP or HTTPS application. |
| `rix::Request` | Read named route parameters, query parameters, headers, JSON and request body data. |
| `rix::Response` | Set status, headers, text or JSON content, or return a file. |
| Middleware | Process a request before or after a route handler. |
| `rix::Validation` | Check named request parameters. |

A streaming POST route can read a request body in bounded chunks. File responses transfer content from a path. These operations are useful for uploads and downloads, with application policy and storage handled by your code.

## Server operation

Rix provides an HTTP application runner and an HTTPS runner that uses Vix TLS configuration. `ConcurrentServerConfig` sets limits for active connections, handler workers, pending handlers, deadlines and streaming sizes. The application can be stopped explicitly; a server run returns a `vix::Result` containing statistics or an error.

Resource efficiency is an engineering objective. Configured limits constrain specific server resources; they are not a cap on total process memory. Applications still own their allocations, storage, authentication and authorization policies.

Server foundation validation is scoped to Linux x86-64. Applications targeting other platforms need their own build and runtime validation.

[Server configuration](/docs/server-configuration/) · [API reference](/docs/reference/)

## Where Rix fits

[Vix.cpp](https://www.vixcpp.com/) remains a general-purpose native C++ platform. Rix specializes its HTTP and HTTPS foundations for web applications. Independent Rix libraries such as [PDF](/libraries/pdf/) and [CSV](/libraries/csv/) can be used without the Framework.
