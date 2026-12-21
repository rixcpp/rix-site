---
title: Published interfaces outside the initial guide perimeter
description: Rix Framework 0.1.0 interfaces available in the package without initial qualification.
route: /docs/reference/availability/
version: 0.1.0
---
# Published interfaces outside the initial guide perimeter

These names occur in the published `rixcpp/rix` 0.1.0 headers. They were introduced after the approved Registry consumer baseline or have not been qualified for the initial application guides. This record establishes availability only. It does not provide usage instructions, a support promise, or a statement that the interface is absent.

Multipart and Server-Sent Events are explicitly marked experimental in their public headers. The other entries below are outside the initial guide perimeter; they are not automatically classified as experimental. Consult the linked declarations when evaluating them, and pin the package revision for such use.

The [initial reference](/docs/reference/) covers the approved application subset and separately labels lower-level interfaces.

## `<rix/Cookies.hpp>`

- <span id="api-1c6567232766"></span>`rix::SameSite` (enum). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L36).
- <span id="api-6c92695097d9"></span>`rix::SameSite::Unspecified` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L38).
- <span id="api-0638102a81b0"></span>`rix::SameSite::Lax` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L39).
- <span id="api-2866a2493b10"></span>`rix::SameSite::Strict` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L40).
- <span id="api-1fba927770d5"></span>`rix::SameSite::None` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L41).
- <span id="api-475b4c6d6f7b"></span>`rix::CookieOptions` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L79).
- <span id="api-b092274f689a"></span>`rix::CookieOptions::path` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L82).
- <span id="api-975543208cbf"></span>`rix::CookieOptions::domain` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L85).
- <span id="api-e15ec9c87cd7"></span>`rix::CookieOptions::expires` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L94).
- <span id="api-761a74585da3"></span>`rix::CookieOptions::max_age` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L97).
- <span id="api-24168d151b12"></span>`rix::CookieOptions::http_only` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L100).
- <span id="api-e8bdfcbec16a"></span>`rix::CookieOptions::secure` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L103).
- <span id="api-08dda33208a8"></span>`rix::CookieOptions::same_site` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cookies.hpp#L106).

## `<rix/Cors.hpp>`

- <span id="api-140668c90f6a"></span>`rix::CorsPolicy` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L88).
- <span id="api-42db49579e58"></span>`rix::CorsPolicy::origins` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L113).
- <span id="api-7d0a20a9bd28"></span>`rix::CorsPolicy::methods` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L133).
- <span id="api-331b93f02430"></span>`rix::CorsPolicy::headers` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L156).
- <span id="api-0c58f5fa6c91"></span>`rix::CorsPolicy::exposed_headers` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L182).
- <span id="api-586fff244111"></span>`rix::CorsPolicy::credentials` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L209).
- <span id="api-0125ba003261"></span>`rix::CorsPolicy::max_age_seconds` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L231).
- <span id="api-db6f8c8279dc"></span>`rix::cors` (function). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Cors.hpp#L275).

## `<rix/Errors.hpp>`

- <span id="api-29b5b5a017bb"></span>`rix::ErrorKind` (enum). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L68).
- <span id="api-42bd6b6c6086"></span>`rix::ErrorKind::NotFound` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L76).
- <span id="api-5e5658135296"></span>`rix::ErrorKind::MethodNotAllowed` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L87).
- <span id="api-276afd013f0e"></span>`rix::ErrorKind::Validation` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L98).
- <span id="api-938d1def5f23"></span>`rix::ErrorKind::Internal` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L109).
- <span id="api-342eb8a8353a"></span>`rix::ErrorContext` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L155).
- <span id="api-049a466468e1"></span>`rix::ErrorContext::kind` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L167).
- <span id="api-fb74cd195c1b"></span>`rix::ErrorContext::allowed_methods` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L184).
- <span id="api-83819d2d82c8"></span>`rix::ErrorContext::field` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L202).
- <span id="api-775e2fcb05f3"></span>`rix::ErrorContext::message` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L221).
- <span id="api-b16f9674d2db"></span>`rix::ErrorContext::exception` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L249).
- <span id="api-b09712aa6ad1"></span>`rix::ErrorHandler` (alias). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L291).
- <span id="api-68205fb5274a"></span>`rix::ValidationFailure` (class). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L339).
- <span id="api-f7fd57d4958c"></span>`rix::ValidationFailure::ValidationFailure` (constructor). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L358).
- <span id="api-cf3a3ee4654b"></span>`rix::ValidationFailure::field` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L376).
- <span id="api-b6458d937724"></span>`rix::ValidationFailure::message` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L392).
- <span id="api-f7d23f40b07e"></span>`rix::ValidationFailure::what` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Errors.hpp#L415).

## `<rix/Multipart.hpp>`

- <span id="api-85bf68354ca6"></span>`rix::malformed_multipart` (constant). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L82).
- <span id="api-a6c27caa672e"></span>`rix::multipart_limit_exceeded` (constant). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L98).
- <span id="api-60264480ea90"></span>`rix::MultipartOptions` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L154).
- <span id="api-64a5a591e441"></span>`rix::MultipartOptions::storage_directory` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L178).
- <span id="api-6031ce186e68"></span>`rix::MultipartOptions::max_total_bytes` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L195).
- <span id="api-a04ca9eb8b30"></span>`rix::MultipartOptions::max_part_bytes` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L212).
- <span id="api-3a40c0078a89"></span>`rix::MultipartOptions::max_field_bytes` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L228).
- <span id="api-6a1cf2fefcd5"></span>`rix::MultipartOptions::max_parts` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L244).
- <span id="api-7be8ad130304"></span>`rix::MultipartOptions::max_files` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L262).
- <span id="api-021044b63d2c"></span>`rix::MultipartOptions::max_header_bytes` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L280).
- <span id="api-959923db0ec6"></span>`rix::MultipartFile` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L318).
- <span id="api-d4801e94241e"></span>`rix::MultipartFile::field_name` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L331).
- <span id="api-6c493bcb7872"></span>`rix::MultipartFile::filename` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L350).
- <span id="api-6d30598e4d5a"></span>`rix::MultipartFile::content_type` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L371).
- <span id="api-a0d63f7985ef"></span>`rix::MultipartFile::path` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L393).
- <span id="api-34c2bb5587bb"></span>`rix::MultipartFile::size` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L406).
- <span id="api-3a2b6506ffb8"></span>`rix::MultipartForm` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L435).
- <span id="api-c8e8668f6398"></span>`rix::MultipartForm::fields` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L455).
- <span id="api-50d287d4d93d"></span>`rix::MultipartForm::files` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L474).
- <span id="api-42bd558a23b3"></span>`rix::parse_multipart` (function). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Multipart.hpp#L573).

## `<rix/Request.hpp>`

- <span id="api-8fc75f1a554d"></span>`rix::Request::Request` (constructor). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L182).
- <span id="api-a8dec28bb060"></span>`rix::Request::allowed_methods` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L246).
- <span id="api-3fd5ab79b283"></span>`rix::Request::query_value` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L392).
- <span id="api-91293acf0570"></span>`rix::Request::param_value` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L462).
- <span id="api-03ec4a8ea0e7"></span>`rix::Request::cookie` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L540).
- <span id="api-463bfd7b2924"></span>`rix::Request::stream_chunk_limit` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L677).
- <span id="api-85ad9ff03bc2"></span>`rix::Request::multipart` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Request.hpp#L881).

## `<rix/Response.hpp>`

- <span id="api-42e481180060"></span>`rix::Response::status_code` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L288).
- <span id="api-5fee5a8422a2"></span>`rix::Response::header_value` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L452).
- <span id="api-395fc5f2131d"></span>`rix::Response::sse` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L638).
- <span id="api-70678284b70e"></span>`rix::Response::cookie` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L696).
- <span id="api-83b56662323c"></span>`rix::Response::delete_cookie` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L744).
- <span id="api-7b895adf3778"></span>`rix::Response::take_sse` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Response.hpp#L967).

## `<rix/Router.hpp>`

- <span id="api-8ab6bd224553"></span>`rix::App::Group` (class). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L400).
- <span id="api-a2fbc25a3bb4"></span>`rix::App::Group::Group` (constructor). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L404).
- <span id="api-d448bcb8ab73"></span>`rix::App::Group::operator=` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L407).
- <span id="api-125ecb507955"></span>`rix::App::Group::Group` (constructor). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L410).
- <span id="api-a33198af94e7"></span>`rix::App::Group::operator=` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L413).
- <span id="api-9d632fdec941"></span>`rix::App::Group::use` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L436).
- <span id="api-c6545e575460"></span>`rix::App::Group::group` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L455).
- <span id="api-dbb2dc5fe764"></span>`rix::App::Group::get` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L472).
- <span id="api-99f921b14a73"></span>`rix::App::Group::post` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L499).
- <span id="api-aa55eecae96d"></span>`rix::App::Group::head` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L524).
- <span id="api-1e6f9ce95702"></span>`rix::App::Group::patch` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L549).
- <span id="api-f3026d12f76d"></span>`rix::App::Group::put` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L574).
- <span id="api-8140cba1289c"></span>`rix::App::Group::del` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L599).
- <span id="api-b404bdbceb40"></span>`rix::App::Group::options` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L624).
- <span id="api-9356875b8346"></span>`rix::App::Group::stream_post` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L658).
- <span id="api-aefd03a49511"></span>`rix::App::on_error` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L793).
- <span id="api-ce1861dda740"></span>`rix::App::group` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L826).
- <span id="api-3e4c0889f9a4"></span>`rix::App::head` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L899).
- <span id="api-366a4aa72ddb"></span>`rix::App::patch` (function_template). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Router.hpp#L924).

## `<rix/Sse.hpp>`

- <span id="api-21f13efb2222"></span>`rix::invalid_sse_event` (constant). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L97).
- <span id="api-80a01c3a5703"></span>`rix::sse_limit_exceeded` (constant). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L116).
- <span id="api-2ae0d9b4dd01"></span>`rix::SseEvent` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L173).
- <span id="api-e5e949e4e2ed"></span>`rix::SseEvent::data` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L191).
- <span id="api-4894f14b3f06"></span>`rix::SseEvent::event` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L211).
- <span id="api-d7981631b5e9"></span>`rix::SseEvent::id` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L228).
- <span id="api-43581db20c56"></span>`rix::SseEvent::retry_ms` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L246).
- <span id="api-b5c9fcddca34"></span>`rix::SseOptions` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L288).
- <span id="api-4fa9c1586d9b"></span>`rix::SseOptions::max_event_bytes` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L304).
- <span id="api-b49c8651a3db"></span>`rix::SseOptions::max_total_bytes` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L320).
- <span id="api-146b8df85afe"></span>`rix::SseOptions::max_events` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L337).
- <span id="api-3e204d2464fd"></span>`rix::SseWriter` (class). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L404).
- <span id="api-757e8749ae00"></span>`rix::SseWriter::SseWriter` (constructor). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L416).
- <span id="api-0552b462a086"></span>`rix::SseWriter::operator=` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L425).
- <span id="api-e93f4705838a"></span>`rix::SseWriter::send` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L481).
- <span id="api-71f7f4c47beb"></span>`rix::SseWriter::comment` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L524).
- <span id="api-118c08463016"></span>`rix::SseWriter::cancelled` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L552).
- <span id="api-b8de95dda8e7"></span>`rix::SseWriter::events_sent` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L574).
- <span id="api-8e6a286a695d"></span>`rix::SseWriter::bytes_sent` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L599).
- <span id="api-6b88d314b9ac"></span>`rix::SseProducer` (alias). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L759).
- <span id="api-8480700374ea"></span>`rix::SseBody` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L785).
- <span id="api-746199ea336d"></span>`rix::SseBody::producer` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L794).
- <span id="api-a0c8f839b6e0"></span>`rix::SseBody::options` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Sse.hpp#L803).

## `<rix/Stream.hpp>`

- <span id="api-36fc384e3340"></span>`rix::StreamExchange::cancelled` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Stream.hpp#L647).

## `<rix/Validation.hpp>`

- <span id="api-8c6494d01a57"></span>`rix::Validation::apply` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L687).
- <span id="api-615600a105fd"></span>`rix::Validation::require_valid` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/Validation.hpp#L734).

## `<rix/ValidationRules.hpp>`

- <span id="api-8f19ed9c9e89"></span>`rix::ValidationSource` (enum). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L79).
- <span id="api-d5c14928441b"></span>`rix::ValidationSource::Body` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L88).
- <span id="api-5668773fbf89"></span>`rix::ValidationSource::Query` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L97).
- <span id="api-83f0fb7391c3"></span>`rix::ValidationSource::Param` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L106).
- <span id="api-098f92a6be5e"></span>`rix::ValidationType` (enum). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L128).
- <span id="api-d8e2db44838d"></span>`rix::ValidationType::Any` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L138).
- <span id="api-25245b11dd1d"></span>`rix::ValidationType::String` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L143).
- <span id="api-2e25239e7e49"></span>`rix::ValidationType::Integer` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L153).
- <span id="api-6373aea6b7f5"></span>`rix::ValidationType::Number` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L162).
- <span id="api-a220bf540e69"></span>`rix::ValidationType::Boolean` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L167).
- <span id="api-c7b8f896f7ac"></span>`rix::ValidationType::Object` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L172).
- <span id="api-6d0d19baf622"></span>`rix::ValidationType::Array` (enumerator). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L179).
- <span id="api-134307b3a3cd"></span>`rix::ValidationRule` (struct). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L250).
- <span id="api-25774e150ea8"></span>`rix::ValidationRule::source` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L263).
- <span id="api-edbbaf961612"></span>`rix::ValidationRule::name` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L291).
- <span id="api-9d9512238750"></span>`rix::ValidationRule::type` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L310).
- <span id="api-4debc9a1ec37"></span>`rix::ValidationRule::required` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L334).
- <span id="api-9a1d48301262"></span>`rix::ValidationRule::minimum_length` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L359).
- <span id="api-624ba4518420"></span>`rix::ValidationRule::maximum_length` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L381).
- <span id="api-cdd35977e6d3"></span>`rix::ValidationRule::minimum_number` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L407).
- <span id="api-385f6acd3eda"></span>`rix::ValidationRule::maximum_number` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L432).
- <span id="api-9ddad156bf3f"></span>`rix::ValidationRule::element_type` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L459).
- <span id="api-acce8a488210"></span>`rix::ValidationRule::allowed_values` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L489).
- <span id="api-2885bbeac23a"></span>`rix::ValidationRule::custom` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L528).
- <span id="api-bd0090ecd69d"></span>`rix::ValidationRule::custom_message` (field). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L551).
- <span id="api-8472a2c62b00"></span>`rix::ValidationRules` (class). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L610).
- <span id="api-f27ed6546494"></span>`rix::ValidationRules::add` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L649).
- <span id="api-6357ac8cc3aa"></span>`rix::ValidationRules::rules` (method). [Published declaration](https://github.com/rixcpp/rix/blob/1bdfcd296de4cbade9a6a00d97ecece04c374ce6/include/rix/ValidationRules.hpp#L685).
