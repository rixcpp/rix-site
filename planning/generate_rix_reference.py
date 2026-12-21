"""Render reviewed Rix 0.1.0 reference structure from the identity inventory.

The data below is editorial content for the supported pin-era interfaces. Exact
signatures and anchors come from rix-public-api.json; post-pin additions are
kept in a separate availability record. Review generated Markdown before use.
"""
from pathlib import Path
from collections import defaultdict, Counter
import json
import re
import textwrap

ROOT=Path(__file__).resolve().parents[1]
source=json.loads((ROOT/'planning/rix-public-api.json').read_text())
disposition=json.loads((ROOT/'planning/rix-reference-disposition.json').read_text())
by_key={x['key']:x for x in source['entities']}
rows=[x for x in disposition['entities'] if x['disposition'] in ('initial_reference','baseline_reference_only','external_alias_reference')]
assert len(rows)==187

# Each page explains a distinct interface rather than using a generic template paragraph.
META={
 'httpsserver/httpsconcurrentserver':('rix::HttpsConcurrentServer','A concurrent HTTPS server with bounded handler admission. It composes Rix server policy with Vix TLS and Network facilities. This lower-level type is available in 0.1.0 but is not the Registry server\'s direct application interface.','Construction validates server and TLS options. `serve` and `serve_stream` block while serving. `request_stop` requests cancellation; `stop` waits; `stop_gracefully` closes admission for a grace period before cancellation. A timed-out stop can leave accepted work running. Keep the server and callback captures alive until serving returns.','''rix::ConcurrentServerConfig config;
vix::tls::TlsServerOptions tls;
tls.certificate_chain_file = certificate_path;
tls.private_key_file = private_key_path;
auto started = rix::HttpsConcurrentServer::start(config, tls);
if (!started)
{
    return started.error();
}''','/docs/security/https/'),
 'httpsserver/httpsserver':('rix::HttpsServer','A sequential HTTPS server for explicit, one-connection serving. TLS configuration belongs to Vix. This lower-level interface is published but is not directly used by the Registry application.','Create, serve and close on the same thread. `serve_one` blocks for one exchange and accepts an optional Vix cancellation token. `close` retires the listener; check its result. The type is movable but cannot be copied.','''rix::ServerConfig config;
vix::tls::TlsServerOptions tls;
tls.certificate_chain_file = certificate_path;
tls.private_key_file = private_key_path;
auto started = rix::HttpsServer::start(config, tls);
if (!started)
{
    return started.error();
}''','/docs/security/https/'),
 'json/functions':('rix::json','Convenience overloads construct a `rix::Json` object. The no-argument overload returns an empty object; the template accepts alternating key and value arguments.','`rix::Json` is an alias of the packaged nlohmann JSON type. Allocation, conversion and serialization behavior belong to that implementation. Supply keys convertible to strings and values accepted by the JSON library.','''rix::Json empty = rix::json();
rix::Json result = rix::json("ok", true, "count", 3);''','/docs/framework/json/'),
 'json/json':('rix::Json','Alias for the nlohmann JSON value type used by Rix request and response operations. Rix does not define a separate JSON value model.','This alias owns JSON values according to the upstream library. `Request::json_body()` returns an owned optional value; `Response::json()` serializes it. Consult the upstream JSON reference for the full value API and exception behavior.','''rix::Json document = rix::Json::object();
document["ok"] = true;''','/docs/framework/json/'),
 'request/request':('rix::Request','Handler-facing view of the current HTTP exchange. It exposes method, target, path, parameters, headers, buffered body, JSON and streaming operations.','The `Request` borrows the Vix HTTP request, route parameters and optional stream exchange. Do not retain it or returned string views after the handler or middleware call. `set` and `context` hold request-local JSON values; the same `Request` is not generally thread-safe. Missing query, parameter and header values appear as empty views.','''std::string item_id{request.param("id")};
std::string_view agent = request.header("User-Agent");
// Copy agent before retaining it beyond this handler.''','/docs/framework/request/'),
 'response/filebody':('rix::Response::FileBody','Metadata for a file selected by `Response::file`. The response stores a path and declared media type, then opens the file during transfer.','The path is application-selected. Constructing `FileBody` or calling `file` does not establish existence, authorization or successful delivery. Keep the file available through transfer.','''rix::Response response;
response.file("public/manual.pdf", "application/pdf");''','/docs/framework/file-responses/'),
 'response/response':('rix::Response','Builds the HTTP status, headers and body returned by an application handler. `Response` owns prepared text or serialized JSON and can hold a file plan and completion callback.','Construction is distinct from transfer. `file` stores a path for later opening. `on_complete` runs only after the transfer path reports success; it is not a client application acknowledgment. Body-producing methods reject no-body statuses. Callback captures must remain alive until transfer or abandonment.','''rix::Response response;
response.created().header("Cache-Control", "no-store");
response.json("created", true);
return response;''','/docs/framework/response/'),
 'router/app':('rix::App','Owns route registrations, middleware and server configuration for a web application. It adapts handlers to Rix requests and responses and runs HTTP or HTTPS through Vix-backed concurrent servers.','Register routes and middleware before serving. `run` and `run_https` block and return Vix results. `stop` can be called from another thread and requests cancellation immediately. Keep captured state alive until serving completes. Copy construction and assignment are deleted.','''rix::App app;
app.get("/health", []()
{
    return "ok";
});
auto result = app.run(8080);
if (!result)
{
    return 1;
}''','/docs/framework/application/'),
 'router/middleware':('rix::Middleware','Callable signature for synchronous middleware composition. It receives the current `Request` and a one-use `Next` continuation, and returns a `Response`.','Application-wide middleware is registered with `App::use`; route-specific middleware follows the handler argument during route registration. The same callable can run for concurrent requests, so mutable shared captures need synchronization. Returning without calling `next()` short-circuits dispatch.','''app.use([](rix::Request &request, rix::Next &next) -> rix::Response
{
    rix::Response response = next();
    response.header("X-Example", "1");
    return response;
});''','/docs/framework/middleware/'),
 'router/next':('rix::Next','Synchronous continuation passed into a middleware call. Calling it invokes the next middleware or route handler and returns its response.','`Next::operator()` can be called once. A repeated call throws `std::logic_error`. Do not retain the `Next` object after middleware returns. It is noncopyable and nonmovable.','''rix::Response response = next();
response.header("X-Example", "1");
return response;''','/docs/framework/middleware/'),
 'server/concurrenthandler':('rix::ConcurrentHandler','Callback type accepted by the lower-level concurrent server. It receives a Vix HTTP request and cancellation token and returns a Vix result containing a Vix HTTP response.','The callback can run concurrently for separate requests. It must synchronize shared state and observe cancellation in operations it controls. An arbitrary blocking callback cannot be forcibly unwound.','''rix::ConcurrentHandler handler =
    [](const vix::http::Request &request, vix::CancellationToken token)
        -> vix::Result<vix::http::Response>
{
    (void)request;
    (void)token;
    return vix::http::Response{};
};''','/docs/architecture/concurrency/'),
 'server/concurrentserverconfig':('rix::ConcurrentServerConfig','Extends `ServerConfig` with concurrent admission, handler, persistent-connection and streaming limits. It is used by `App` and the lower-level concurrent servers.','Validation occurs during server startup. Connection capacity, worker capacity and pending-work capacity are separate. `max_reserved_message_bytes` is a logical reservation budget, not a resident-memory ceiling. The inherited `ServerConfig` fields and Vix HTTP limits also apply.','''rix::ConcurrentServerConfig config;
config.max_active_connections = 32;
config.handler_workers = 2;
config.pending_handlers = 2;''','/docs/production/configuration/'),
 'server/errors':('Rix server error identities','Rix declares six server error identities of the Vix-owned `vix::ErrorIdentity` type. They identify selected configuration, lifecycle, cancellation and handler failures.','A failed `vix::Result` carries an error identity and message. Other failures can originate from Vix Network, HTTP, TLS, Files or Concurrency; these six constants do not enumerate every possible failure. A transport error after partial transfer may not become an HTTP response.','''auto started = rix::HttpServer::start(config);
if (!started && started.error().identity() == rix::invalid_configuration)
{
    // Report an invalid server configuration.
}''','/docs/framework/error-handling/'),
 'server/handler':('rix::Handler','Callback type for a lower-level sequential or concurrent server. It maps a Vix HTTP request to a Vix result containing a Vix HTTP response.','The callback returns a Vix result, not a Rix `Response`. The sequential server invokes it on its serving thread; concurrent serving can invoke callbacks on workers. Capture lifetimes must cover execution.','''rix::Handler handler = [](const vix::http::Request &request)
    -> vix::Result<vix::http::Response>
{
    (void)request;
    return vix::http::Response{};
};''','/docs/architecture/execution-model/'),
 'server/httpconcurrentserver':('rix::HttpConcurrentServer','Lower-level concurrent HTTP server with explicit handler callbacks, bounded admission and lifecycle operations. `App` uses this server family internally; Registry code uses `App`, not this type directly.','`start` validates configuration and binds. `serve` and `serve_stream` block. `request_stop` is a non-waiting cancellation request; `stop` requests cancellation and waits. `stop_gracefully` first closes admission for a grace period, then requests cancellation if work remains. A timeout leaves accepted work to retire.','''rix::ConcurrentServerConfig config;
auto started = rix::HttpConcurrentServer::start(config);
if (!started)
{
    return started.error();
}''','/docs/production/graceful-shutdown/'),
 'server/httpserver':('rix::HttpServer','Lower-level sequential HTTP server that serves one connection at a time through a Vix HTTP handler. It is distinct from the concurrent `App` path.','Create, serve and close on the same thread. `serve_one` blocks for an exchange and accepts an optional Vix cancellation token. The type can be moved at construction but not copied or move-assigned.','''rix::ServerConfig config;
auto started = rix::HttpServer::start(config);
if (!started)
{
    return started.error();
}''','/docs/architecture/execution-model/'),
 'server/serverconfig':('rix::ServerConfig','Base server configuration shared by sequential and concurrent HTTP and HTTPS servers. It controls binding, listener backlog, exchange timeout and Vix HTTP message limits.','Numeric IPv4 or IPv6 binding is required. Startup validates the backlog, timeout and Vix HTTP ceilings. `port = 0` requests an OS-selected port for a direct server start; `App::run(port)` supplies its own port.','''rix::ServerConfig config;
config.bind_address = "127.0.0.1";
config.port = 0;
config.operation_timeout_ms = 5000;''','/docs/production/configuration/'),
 'server/serverlifecycle':('rix::ServerLifecycle','Enumeration reported by `ServerStats::lifecycle` for the concurrent server lifecycle. It distinguishes ready, running, admission-closed, draining, cancellation and terminal states.','These values expose current lifecycle observation. They do not imply that every application sees every intermediate state or that a handler is forcibly interrupted at a transition.','''if (stats.lifecycle == rix::ServerLifecycle::IncompleteShutdown)
{
    // Accepted work has not finished retiring.
}''','/docs/production/graceful-shutdown/'),
 'server/serverstats':('rix::ServerStats','Snapshot of concurrent server lifecycle, connection and handler counters. `App::run` returns it when serving ends; lower-level concurrent servers expose `stats()` while active.','`reserved_message_bytes` and `peak_reserved_message_bytes` report logical capacity reservations, not allocated memory or RSS. Counters reflect the server implementation at the snapshot point and do not replace request-level logs or metrics.','''rix::ServerStats stats = server.stats();
if (stats.handler_rejections != 0)
{
    // Inspect application load and capacity policy.
}''','/docs/production/observability/'),
 'stream/streamexchange':('rix::StreamExchange','Represents a streaming HTTP exchange for the lower-level `StreamingHandler` interface. It coordinates incremental request reads and response writes through Vix HTTP.','The exchange is valid only while its handler runs. Read buffers belong to the caller until `read_body` returns; writes copy one bounded chunk before transmission. A failed result or cancellation must be handled before continuing. `Request::read_body` is the application-level streaming access used by `App::stream_post`.','''std::array<std::byte, 8192> buffer{};
auto part = exchange.read_body(buffer);
if (!part)
{
    return part.error();
}''','/docs/framework/streaming/'),
 'stream/streaminghandler':('rix::StreamingHandler','Callback type for a lower-level streaming server. It receives a parsed Vix request head, `StreamExchange` and Vix cancellation token, then returns a Vix result.','The callback must finish or fail the exchange according to the streaming operations. Its borrowed head and exchange must not be retained after invocation. `App::stream_post` adapts an application handler with `Request` instead.','''rix::StreamingHandler handler =
    [](const vix::http::StreamRequestHead &head,
       rix::StreamExchange &exchange,
       vix::CancellationToken token) -> vix::Result<void>
{
    (void)head;
    (void)token;
    vix::http::Response response;
    auto begun = exchange.begin_response(response, 0);
    if (!begun)
    {
        return begun.error();
    }
    return exchange.finish_response();
};''','/docs/framework/streaming/'),
 'validation/validation':('rix::Validation','Fluent validator for a borrowed `Request`. The initial reference covers object, required-field, string, integer, boolean, parameter and query checks plus `value()` and `error()`.','Validation retains the first failure. Body checks parse JSON lazily and require an object. The validator borrows its `Request` and owns parsed JSON and diagnostics. Text checks use C character classification; they do not validate arbitrary Unicode identifiers or authorize an operation.','''rix::Validation validation{request};
validation.body_object().required("name").string("name", 1, 80);
if (auto error = validation.error())
{
    return std::move(*error);
}''','/docs/framework/validation/'),
}

FIELD={
 'rix::ServerConfig::bind_address':'Numeric IPv4 or IPv6 address. The default binds loopback. An empty or unparsable address fails server startup.',
 'rix::ServerConfig::port':'Unsigned 16-bit TCP port. Zero requests an OS-assigned port for direct server start; `App::run(port)` replaces the stored port for that call.',
 'rix::ServerConfig::backlog':'Positive requested listener backlog. The operating system determines the effective queue behavior; zero fails validation.',
 'rix::ServerConfig::operation_timeout_ms':'Exchange operation deadline in milliseconds, accepted range 1 to 30000. It does not forcibly interrupt arbitrary user code.',
 'rix::ServerConfig::limits':'Vix HTTP `Limits`. Request/response body, header, trailer and aggregate ceilings interact and are validated against Vix maximums. See the configuration guide for every field and default.',
 'rix::ConcurrentServerConfig::max_active_connections':'Accepted range 1 to 1024. Counts admitted connections, including pending TLS handshakes, not simultaneously running handlers.',
 'rix::ConcurrentServerConfig::handler_workers':'Accepted range 1 to 64. Fixed Vix Concurrency worker count; blocking callbacks occupy workers.',
 'rix::ConcurrentServerConfig::pending_handlers':'Accepted range 0 to 1024. Additional bounded handler work slots; exhaustion can reject work without an HTTP response.',
 'rix::ConcurrentServerConfig::max_reserved_message_bytes':'Zero derives a logical budget. A nonzero value must cover at least one per-connection reservation. It can lower admission capacity but does not cap process RSS.',
 'rix::ConcurrentServerConfig::keep_alive':'False by default. When true, connection reuse is subject to request-count and idle limits.',
 'rix::ConcurrentServerConfig::max_requests_per_connection':'Accepted range 1 to 10000. Applies to an opted-in persistent connection; the field is validated even when keep-alive is disabled.',
 'rix::ConcurrentServerConfig::idle_timeout_ms':'Accepted range 1 to 30000 milliseconds between persistent exchanges. It is not the overall handler duration limit.',
 'rix::ConcurrentServerConfig::max_stream_request_bytes':'Accepted range 1 byte to 1 GiB for the total streamed request body. Application parsing and storage can have separate limits.',
 'rix::ConcurrentServerConfig::max_stream_response_bytes':'Accepted range 1 byte to 1 GiB for streamed response and file transfer bodies.',
 'rix::ConcurrentServerConfig::stream_chunk_bytes':'Accepted range 1 to 16384 bytes per streaming operation. Application buffers passed to `read_body` must fit.',
}
NOTES={
 'rix::Request::query':'Returns the first matching query value. Missing and present-empty values both return an empty view; this accessor does not percent-decode or validate the value.',
 'rix::Request::param':'Returns a borrowed segment captured by the selected route. An unknown parameter name returns an empty view. Interpret and validate the text in application code.',
 'rix::Request::header':'Matches header names without case sensitivity and returns the first matching borrowed value. Missing and empty values are not distinguished.',
 'rix::Request::body':'Returns a borrowed view of the buffered body. A streaming route does not first assemble that full body for the handler.',
 'rix::Request::json_body':'Returns an owned optional JSON value. Parse failure yields `std::nullopt`; valid JSON `null` remains present. It does not validate field semantics.',
 'rix::Request::read_body':'Only valid for a streaming route. Returns a Vix result with `bytes` and `end`; the caller owns the span, and a short read is not necessarily end-of-input.',
 'rix::Request::save_to':'Creates a new file, consumes the streamed body and returns bytes written. Existing destinations fail. On incomplete transfer the implementation attempts to close and remove the partial file.',
 'rix::Request::set':'Stores an owned JSON value in request-local context under the supplied key. It does not share the value between requests.',
 'rix::Request::context':'Returns a pointer to request-local JSON or `nullptr` when absent. The pointer is invalid after the request or context mutation invalidates it.',
 'rix::Response::status':'Accepts status values 200 through 599; otherwise throws `std::invalid_argument`. Selecting 204, 205 or 304 clears an earlier body or file plan.',
 'rix::Response::header':'Adds or replaces a header by case-insensitive name. The response owns copied name and value strings.',
 'rix::Response::text':'Copies bytes into the response and sets `Content-Type: text/plain; charset=utf-8`. Throws `std::logic_error` for a no-body status.',
 'rix::Response::file':'Stores a path and content type. The file is opened during transfer, so construction does not establish existence or successful delivery.',
 'rix::Response::on_complete':'Stores a no-argument callback invoked after successful transfer completion. Failure or interruption can skip it; a callback exception is caught by the transfer path.',
 'rix::Response::take':'Moves out the Vix HTTP response. Use only when the Rix response will no longer be modified.',
 'rix::Response::file_body':'Returns a pointer to the optional file plan or null. The pointer borrows the `Response` and is invalid after its state is moved or destroyed.',
 'rix::Response::take_completion':'Moves out the stored completion callback. It does not invoke the callback.',
 'rix::App::use':'Registers application-wide synchronous middleware before serving. Empty middleware throws `std::invalid_argument`; mutation while running throws `std::logic_error`.',
 'rix::App::run':'Supplies the port, starts HTTP serving and blocks until it ends. Returns `vix::Result<ServerStats>`; binding and configuration failures return errors.',
 'rix::App::run_https':'Like `run`, but composes Vix TLS server options. TLS setup or binding can fail before serving; handshakes can fail per connection.',
 'rix::App::stop':'Requests cancellation immediately and waits up to `wait_ms`. It can be called from another thread; timeout does not forcibly terminate user code.',
 'rix::App::local_endpoint':'Returns the bound Vix endpoint while running, or a failed result if the application is not serving.',
 'rix::Next::operator()':'Invokes the next middleware or handler once and returns its response. A second call throws `std::logic_error`.',
 'rix::Validation::error':'Returns no response when validation passed, or an HTTP 400 JSON response describing the first failure. The application must return it explicitly.',
 'rix::Validation::value':'Borrows the validator-owned parsed JSON; use after a successful body check while the validator remains alive.',
 'rix::StreamExchange::read_body':'Reads into caller-owned storage. A failed Vix result can represent interruption, transport failure or a limit; inspect before using the returned chunk.',
 'rix::StreamExchange::write_body':'Copies one bounded chunk before transmission. Do not assume a successful call proves remote application consumption.',
 'rix::StreamExchange::finish_response':'Completes response framing. It can fail if the transfer is interrupted or the exchange state is invalid.',
}
for method in ('get','post','put','del','options','stream_post'):
    verb={'del':'DELETE','stream_post':'POST'}.get(method,method.upper())
    NOTES['rix::App::'+method]=f'Registers a {verb} route before serving. The path must be canonical; ambiguous same-method patterns are rejected. `stream_post` exposes incremental body reads.' if method=='stream_post' else f'Registers a {verb} route before serving. The path must be canonical; ambiguous same-method patterns are rejected. Middleware parameters are applied to this route.'


def clean_summary(e):
    text=e.get('behavior','')
    if text.startswith('Header summary: '):
        text=text[len('Header summary: '):]
        text=text.replace(' Implementation and tests required before a public guarantee.','')
    if text.startswith('Unverified'):
        dec=e['declaration']
        if '= delete' in dec:
            return 'This operation is deleted; the type cannot be used through this copy or move operation.'
        if '= default' in dec:
            return 'This special member uses the compiler-generated implementation indicated by the declaration.'
        return 'Use the exact declaration below; no broader behavioral or compatibility contract has been approved.'
    return text

def render_decl(dec,indent=''):
    return textwrap.indent(textwrap.dedent(dec).strip(),indent)

def page_for(route,entities):
    key=route[len('/docs/reference/'):].strip('/')
    title,intro,contract,example,guide=META[key]
    main=[x for x in entities if x['kind'] in ('class','struct','enum')]
    members=[x for x in entities if x not in main]
    h=entities[0]['header'].replace('include/','')
    source_link=entities[0]['source_url']
    desc=intro.split('. ')[0].rstrip('.')+'.'
    status='Reference-only interface: available in 0.1.0; direct Registry use and broader qualification are not established.' if any(x['disposition']=='baseline_reference_only' for x in entities) else 'Initial documented interface available in Rix 0.1.0. Availability does not establish a cross-version compatibility guarantee.'
    heading=title.replace('ConcurrentServerConfig','Concurrent<wbr>ServerConfig').replace('ConcurrentServer','Concurrent<wbr>Server')
    out=['---',f'title: {title}',f'description: {desc}',f'route: {route}','version: 0.1.0','---',f'# {heading}','',intro,'',status,'',f'**Header:** `<{h}>` · [Published declaration]({source_link})','',contract,'']
    if main and main[0]['kind']=='enum':
        out+=['## Public interface','','The enumerators below form the public declaration in this release.','', '```cpp',main[0]['declaration'],'{']
        out.extend('    '+m['declaration']+(',' if i<len(members)-1 else '') for i,m in enumerate(members))
        out+=['};','```','']
    elif main:
        x=main[0]
        out+=['## Public interface','', 'The synopsis includes the members covered by this initial reference. Private implementation and any separately classified later additions are omitted. Exact signatures are repeated in the addressable member sections.','', '```cpp',x['declaration'],'{','public:']
        for m in members:
            out.append(render_decl(m['declaration'],'    '))
            out.append('')
        out+=['};','```','']
        if x['name']=='rix::ConcurrentServerConfig':out+=['Inherited binding and HTTP limit fields are listed under [ServerConfig](/docs/reference/server/serverconfig/).','']
    if key in ('router/app','server/serverconfig','server/concurrentserverconfig','server/httpserver','server/httpconcurrentserver','httpsserver/httpsserver','httpsserver/httpsconcurrentserver','server/errors','router/middleware'):
        context='In server or application setup, with any referenced configuration values in scope:'
    elif key in ('request/request','response/response','response/filebody','validation/validation','router/next'):
        context='Inside a route handler or middleware callback with the named objects in scope:'
    elif key=='stream/streamexchange':
        context='Inside a lower-level streaming callback with the exchange supplied by the server:'
    elif key=='stream/streaminghandler':
        context='When constructing a lower-level streaming callback:'
    elif key in ('server/serverstats','server/serverlifecycle'):
        context='After obtaining a server statistics snapshot:'
    elif key in ('server/handler','server/concurrenthandler'):
        context='When constructing a lower-level server callback:'
    else:
        context='In application code:'
    out+=['## Example','',context,'', '```cpp',example,'```','']
    if main:
        out+=['## Members','']
    else:
        out+=['## Declarations','']
    duplicates=Counter(x['name'] for x in members)
    seen=defaultdict(int)
    for m in members:
        seen[m['name']]+=1
        short=m['name'].split('::')[-1]
        label=short if duplicates[m['name']]==1 else f'{short} (overload {seen[m["name"]]})'
        anchor=m['anchor'] or re.sub(r'[^a-z0-9]+','-',short.lower()).strip('-')
        out+= [f'### `{label}` {{#{anchor}}}','', '```cpp',m['declaration'],'```','']
        detail=NOTES.get(m['name']) or FIELD.get(m['name']) or clean_summary(by_key[m['key']])
        if m['kind'] in ('constructor','destructor','method') and ('= delete' in m['declaration'] or '= default' in m['declaration']):
            detail=clean_summary(by_key[m['key']])
        out+= [detail,'',f'[Declaration source]({m["source_url"]})','']
    out+=['## Related','',f'- [Usage and behavior]({guide})','- [Compatibility](/docs/compatibility/)','- [Specification status](/docs/specifications/)','']
    if key=='json/json':out.insert(out.index('## Related'), 'The [upstream nlohmann JSON reference](https://json.nlohmann.me/api/basic_json/) documents the underlying value API.\n')
    return '\n'.join(out)

R=defaultdict(list)
for x in rows:
    if x['route']!='/docs/reference/':R[x['route']].append(x)
assert set(k[len('/docs/reference/'):].strip('/') for k in R)==set(META)
for route,entities in R.items():
    path=ROOT/'content/en'/route.strip('/')/'index.md'
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(page_for(route,entities))
print('Generated',len(R),'reference pages for',sum(len(v) for v in R.values()),'identities')
