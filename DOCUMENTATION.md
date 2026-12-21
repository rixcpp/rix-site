# Rix website documentation standards

Write for developers who need to understand a public interface, its result and its limits. Use direct technical English. The [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/) is the editorial reference; the [Microsoft Terminal documentation](https://github.com/microsoft/terminal/tree/main/doc), [cppreference](https://cppreference.com/) and [Rust Standard Library documentation](https://doc.rust-lang.org/std/) are useful examples of technical organization and precise reference writing.

Documentation is a tool for building and operating applications, not a programming course. Start with the operation, declaration or decision the reader came to find. Keep conceptual guides, API reference, normative specifications, production guidance, security responsibilities, Learn material and Engineering articles distinct. Link between them when a fact has one authoritative home.

## Scope and evidence

- Keep Rix Framework, PDF, CSV, Vix.cpp, Vix Registry and Softadastra distinct. A library page owns its API and version history.
- Check the published package, resolved source, public header, implementation and applicable tests before stating a guarantee. A repository HEAD or passing test alone does not qualify production use.
- State the version to which a contract applies. Separate implemented, tested and unverified behavior. Keep limits near the capability they qualify.
- Do not copy internal analysis prose, private paths, deployment details or credentials into public content. Planning records remain under `planning/` and are excluded from `dist/`.
- Do not advertise proposed libraries or post-baseline Framework interfaces as established capabilities.
- Track availability, compatibility commitment, tested behavior, platform evidence, deployment evidence and security evidence separately. A package release or successful test is not a general “stable” or “production ready” status.
- Use **specification** for an intentional owner-approved public contract, **implementation** for a source revision's mechanism, **qualification** for bounded evidence and **observation** for an individual test result. Unapproved drafts stay in `planning/`.
- Treat Vix and third-party types as externally owned. Explain Rix's use of `vix::Result`, cancellation, HTTP, TLS, Files and `nlohmann::json` without copying their full references or assigning their guarantees to Rix.

## Content form

Use one clear question or task per page. Begin with the information a developer needs, then give the interface, behavior, failure paths, ownership and relevant limits. Use paragraphs for concepts, tables for compact comparisons and code for exact usage. Avoid repetitive intros, slogans beyond the approved homepage wording, unqualified performance language and em dashes.

Public Markdown belongs in `content/en/`. Every file starts with `title`, `description` and a stable `route` in frontmatter. A `version` field can scope a page to a package release. The builder provides shared navigation, page layout, metadata, code panels, search indexing and sitemap inclusion. Choose URLs deliberately; changing a published URL requires a redirect and link check.

For future translations, follow `I18N.md`. Preserve technical identifiers and explicit heading anchors across languages. Do not publish a translation until its whole page and navigation are reviewed.

The Framework reference must account for each public identity, including overloads, constructors, destructors, operators, aliases, enum values, constants and configuration fields. A type page may contain its member sections, but each member must have a stable addressable anchor. Show exact qualifiers, defaults and constraints. When evidence is missing, say what is unspecified or omit the promise; do not fill a table by inference. Name the API owner and version at the point where they matter.

Use page structures suited to the material:

- A guide states applicability, the task, relevant operations, behavior, failure and cancellation, ownership, limits and application responsibilities.
- A reference gives the qualified identity, declaring header, exact declaration, parameters/defaults, results/errors/exceptions, preconditions, lifetime, copy/move, threading/blocking/allocation, platform/version and related interfaces where applicable.
- A specification contains approved normative language, applicability, exclusions and conformance evidence. Do not label observed implementation behavior as a specification.
- Production and security pages state operational or trust boundaries, configuration consequences, failure and recovery, and which responsibilities belong to the application, Vix or deployment.

Preserve current public URLs. Add a redirect and link test before changing one. Keep Framework, PDF and CSV versions, histories and reference routes independent. The current `/docs/` entry must represent a reviewed published Framework release; do not expose a complete version option until its content is complete.

## Examples

Use four-space indentation and Allman braces in C++. A complete example must compile and run against the package version named by the page. Show actual output. A fragment must state its required context and be checked in a suitable harness. Handle relevant failures, ownership and cleanup.

For News, write a complete article with its own editorial structure. Keep the article date separate from a package release date. Set `published`, `category`, `author` and a same-day ordering value in frontmatter. The build uses these fields for the News index, homepage, feed and article metadata. Attribute project publications to Rix.cpp unless an individual author has approved attribution. Preserve stable heading anchors and update the unpublished localization fingerprint after reviewing an article edit.

Keep examples focused on the documented operation. State any omitted deployment, security or lifecycle concern that would materially change use of the example. A terminal transcript is useful only when an observed command or output helps; do not attach one mechanically to every snippet. Never claim executable output from a compilation-only check.

Use `cpp`, `toml`, `bash`, `json` or `http` fences for source. Use `terminal` fences for commands and output. Prefix commands with `$ `; output lines have no prompt. The code panel allows copying commands separately from the whole transcript. Keep terminal output exactly as observed.

## Review before publication

Run `npm run build`, `npm run check`, `npm run check:external` and `npm run test:browser`. Verify rendered desktop and mobile pages in the permanent dark appearance, keyboard navigation, contrast, code copying, links, canonical metadata and sitemap scope. Re-run consumer examples when package source or an example changes. Record test scope and unresolved questions in an internal report, not a public page.

For each release, compare the public header declarations with the versioned API inventory. Fail the documentation check on missing or duplicated identities, undocumented overloads or member anchors, stale declarations, links to unavailable APIs, invalid cross-references and unreviewed translated changes. Keep package digests, example results, source fingerprints and review evidence in unpublished records. Planning files must never enter the generated HTML, search index or sitemap.
