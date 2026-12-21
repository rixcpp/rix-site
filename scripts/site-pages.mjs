import { libraries } from './site-data.mjs';
const escapeHtml = value => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;')
  .replaceAll('>', '&gt;').replaceAll('"', '&quot;');

export const homeCode = `#include <rix/rix.hpp>
#include <vix/Print.hpp>

int main()
{
    rix::App app;
    app.get("/", []()
    {
        return "Hello from Rix!";
    });

    auto result = app.run(8080);
    if (!result)
    {
        (void)vix::print("Rix server failed:", result.error().message());
        return 1;
    }
    return 0;
}`;

export function home(panel, articles) {
  const libraryRows = libraries.map(library =>
    `<tr><th scope="row"><a href="${library.entry}">${library.name}</a></th><td>${library.description}</td><td><a href="${library.docs}" aria-label="${library.name} documentation">Documentation →</a></td></tr>`
  ).join('');
  const newsRows = articles.map(({ meta }) => `<li><a href="${meta.route}">${escapeHtml(meta.title)}</a></li>`).join('');
  return `<section class="hero"><div class="home-wrap">
    <h1>Native C++ for the web.</h1>
    <p>A web framework and a collection of reusable C++ libraries.</p>
    <div class="hero-actions"><a class="button button-primary" href="/docs/first-application/">Get started</a><a class="button button-secondary" href="/libraries/">Explore libraries →</a></div>
  </div></section>
  <section class="home-section"><div class="home-wrap framework-feature">
    <div><h2>Rix Framework</h2><p>Routing, request handling and HTTP or HTTPS application execution for native C++ applications. Vix provides the underlying networking and concurrency facilities.</p><div class="section-links"><a href="/docs/first-application/">Get started</a><a href="/framework/">Overview</a><a href="/docs/reference/">API reference</a></div></div>
    <div class="home-example">${panel(homeCode,'cpp')}<p>A complete Rix 0.1.0 HTTP example. See <a href="/docs/first-application/">the first application guide</a> for project setup and execution.</p></div>
  </div></section>
  <section class="home-section"><div class="home-wrap">
    <h2>Libraries</h2><p class="section-intro">PDF and CSV are independent packages. Neither requires Rix Framework.</p>
    <table class="home-libraries"><thead><tr><th scope="col">Library</th><th scope="col">Description</th><th scope="col">Documentation</th></tr></thead><tbody>${libraryRows}</tbody></table><a href="/libraries/">All libraries →</a>
  </div></section>
  <section class="home-section"><div class="home-wrap">
    <h2>The official Vix Registry server is built with Rix.</h2>
    <p>The native server uses Rix for its web application layer.</p>
    <div class="section-links"><a href="/engineering/vix-registry/">Case study</a><a href="https://registry.vixcpp.com/">Vix Registry</a><a href="https://github.com/vixcpp/registry-server">Server source</a></div>
  </div></section>
  <section class="home-section"><div class="home-wrap">
    <h2>Powerful applications should not require powerful hardware.</h2>
    <p>Rix emphasizes native execution and explicit resource policy. The <a href="/docs/architecture/overview/">architecture</a> and <a href="/docs/production/resource-limits/">resource documentation</a> describe the mechanisms and their limits.</p>
  </div></section>
  <section class="home-section"><div class="home-wrap home-tail">
    <div><h2>Community</h2><p>Find the source, report issues and contribute through the <a href="https://github.com/rixcpp">Rix GitHub organization</a>.</p><a href="/community/">Community →</a></div>
    <div><h2>News</h2><ol class="home-news">${newsRows}</ol><a href="/news/">All news →</a></div>
  </div></section>`;
}

export function libraryCatalog() {
  const rows=libraries.map(library => `<tr>
    <th scope="row"><a href="${library.entry}">${library.name}</a><code>${library.package}</code></th>
    <td>${library.description}</td>
    <td>${library.version}</td>
    <td>${library.requirements}</td>
    <td><div class="catalog-table__links"><a href="${library.docs}" aria-label="${library.name} documentation">Documentation</a><a href="${library.reference}" aria-label="${library.name} API reference">API reference</a><a href="${library.source}" aria-label="${library.name} source">Source</a><a href="${library.registry}" aria-label="${library.name} Registry package">Registry</a></div></td>
  </tr>`).join('');
  return `<div class="catalog-page"><h1>Libraries</h1><p>Independent C++ packages for web application development. PDF and CSV do not require Rix Framework.</p><p class="table-scroll-hint">Scroll horizontally for version, requirements and links.</p><div class="table-scroll catalog-scroll" tabindex="0" aria-label="Library catalog table; scroll horizontally to view all columns"><table class="catalog-table"><thead><tr><th scope="col">Library</th><th scope="col">Description</th><th scope="col">Version</th><th scope="col">Requirements</th><th scope="col">Links</th></tr></thead><tbody>${rows}</tbody></table></div></div>`;
}
