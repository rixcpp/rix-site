---
title: Introducing Rix.cpp
description: Why Rix exists, how it relates to Vix.cpp, and how the Framework, libraries and community fit together.
route: /news/introducing-rix/
published: 2026-12-21
category: Announcements
author: Rix.cpp
order: 1
---
# Introducing Rix.cpp {#introducing-rix}

Rix is a native C++ web framework and a growing ecosystem of reusable libraries. The first published packages are [Rix Framework](/framework/), [PDF](/libraries/pdf/) and [CSV](/libraries/csv/). They address different jobs: building a web application, generating a PDF document and processing CSV data.

Rix follows one engineering principle: **Powerful applications should not require powerful hardware.** A native C++ application runs directly on its host, and Rix exposes decisions about admitted work, handler capacity, deadlines and request sizes. Applications also control what they retain in memory. Hardware use still depends on the workload and application code; the principle guides design rather than asserting a benchmark result.

## Why Rix is separate from Vix {#why-rix-is-separate-from-vix}

[Vix.cpp](https://www.vixcpp.com/) is **a C++ programming platform for native software development**. Its Standard, fundamental Domains, Toolchain and [package distribution infrastructure](https://registry.vixcpp.com/) serve applications beyond the web. Vix provides the native communication, concurrency, HTTP and TLS foundations on which Rix Framework builds.

Rix gives web development its own place. The Framework supplies application routing, requests, responses, middleware and server policy. Libraries can address application needs without adding web-specific responsibilities to Vix itself. The two projects therefore have different scopes: Vix remains general purpose, while Rix develops the web application layer and related reusable components.

## Framework, libraries and community {#framework-libraries-and-community}

[Rix Framework](/framework/) is the central web application foundation. It provides an application interface for HTTP and HTTPS, route handlers, request and response processing, middleware and explicit server configuration. The [Framework documentation](/docs/) describes the current public interface and its limits.

[Rix Libraries](/libraries/) are independently versioned packages. PDF generates documents; CSV parses and writes tabular text. Neither requires Rix Framework. They are distributed through Vix Registry, but acquiring them with the Vix Toolchain does not make Vix Standard part of their current public error model. Each package should keep its own dependencies and compatibility information clear.

The [Rix GitHub organization](https://github.com/rixcpp) is the current place to inspect source, report issues and contribute. We expect the ecosystem to grow from concrete engineering needs. A useful contribution needs a maintainable interface, reproducible tests, documentation, and explicit rules for ownership, errors, dependencies and security responsibilities. No formal library admission process has been announced.

Future work may address areas such as data formats, authentication, databases, caching, validation, web communication, observability and background processing. These are possible directions, not announced packages or release commitments. A library should exist because it solves a well-defined problem and can be maintained independently where its responsibility permits.

Rix is developed by [Softadastra](https://softadastra.com/). Start with the [Rix website](https://rixcpp.org/), read the [Framework source](https://github.com/rixcpp/rix), or explore the [published packages](https://registry.vixcpp.com/).
