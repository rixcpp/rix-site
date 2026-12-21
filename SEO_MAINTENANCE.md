# SEO maintenance

Rix pages are static HTML. The content itself must answer a specific developer question. Keep titles, descriptions, headings and links accurate; do not add keyword pages or repeated promotional text.

## Add or update content

1. Add Markdown under `content/en/` with a unique `route`, `title` and `description`. Keep the existing trailing-slash URL pattern. Use one H1 and stable explicit heading anchors for material that may be translated or linked directly.
2. For a library, update the shared package record in `scripts/site-data.mjs`. Keep package version, requirements, repository and Registry links tied to that library. Add its guides and reference under its own `/libraries/<name>/` hierarchy.
3. For API references, use the public inventory and reference disposition for the applicable package version. Keep qualified identifiers in headings and declarations. Run reference coverage checks before publishing.
4. For a release, state its actual package and version. Link to its Registry record, source and affected documentation. Framework, PDF and CSV have separate release histories.
5. For News, add an article under `content/en/news/` with a real publication date, category, project author and permanent route. Article metadata generates the index, homepage list, RSS and structured data. Update localization fingerprints after an English edit.

## URLs, metadata and translations

The generator supplies canonical URLs, social metadata, JSON-LD, search entries and sitemap entries from page metadata. Review the generated HTML rather than assuming those fields are correct. The canonical host is `https://www.rixcpp.org`; the apex redirects there. Preserve historical paths and member anchors. If a route must change, add a permanent redirect to its closest equivalent and test the old URL.

English is the current publication language. Add a `/fr/` page only after the translation and navigation are reviewed. Paired pages receive reciprocal language links; each translation keeps its own canonical URL. Do not copy English content into a French route to increase sitemap size.

Do not add a build date as `lastmod` or claim an update without a real content change. Do not add Analytics or webmaster verification tokens from another project. Verification records and indexing status belong to the authorized Search Console or Bing property, not to a guessed site setting.

## Release checks

Run `npm run build`, `npm run check`, `npm run check:external`, `npm run test:browser` and `git diff --check`. The checks cover routes, reference destinations, links, metadata, sitemap, RSS, accessibility and representative browser behavior. After deployment, run `npm run check:production` to compare the live sitemap, RSS and search index with the final local build, and verify both hostnames, representative content, assets and 404 status. Submit `https://www.rixcpp.org/sitemap.xml` in the authorized webmaster properties when those accounts are available. Sitemap submission does not establish that pages were indexed.

Current technical guidance: [Google Search Central](https://developers.google.com/search/docs), [Schema.org](https://schema.org/), [web.dev](https://web.dev/), and [Vercel redirects](https://vercel.com/docs/routing/redirects).
