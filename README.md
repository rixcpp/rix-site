# Rix.cpp website

Source for the official Rix website. The site is statically generated with Node.js, Markdown, `marked` and `highlight.js`. It uses shared HTML templates and small progressive enhancements. The initial public scope covers Rix Framework and the independent PDF and CSV libraries.

## Work locally

Requires Node.js 22 or later. From this repository:

```terminal
$ npm ci
$ npm run build
$ npm run dev
```

The development preview serves `http://127.0.0.1:4173/` and rebuilds on content or asset changes. `dist/` is generated and ignored by Git.

## Validate

```terminal
$ npm run build
$ npm run check
$ npm run check:redesign-continuity
$ npm run check:external
$ npm run test:browser
$ git diff --check
```

`check` validates generated routes, links, fragments, metadata, the 333-identity Framework reference map and the separate PDF and CSV inventories. The library check verifies every classified identity's declaration, reference anchor or exclusion, source link, navigation, search, sitemap and localization fingerprint. The separate `check:redesign-continuity` verifies all original routes and 262 unchanged Markdown fingerprints; the News and Engineering indexes were deliberately revised; it does not freeze future documentation edits. `npm run check:library-source` additionally compares the library inventories with local source checkouts using libclang 17; it requires the sibling PDF and CSV repositories and is not part of the portable site check. `check:external` verifies the three Registry packages, key destinations, source permalinks and standards links. `test:browser` uses installed Chrome through Playwright at 360, 390, 768, 1024, 1440 and 1920 pixels for representative pages, all-page accessibility, copying, search, permanent dark rendering, no-JavaScript navigation and 404 behavior. Browser screenshots are stored under unpublished `planning/screenshots/`.

News articles live in `content/en/news/`. Their frontmatter drives the News index, the three latest homepage links, `/news/feed.xml`, article metadata and the News localization inventory. `npm run check` verifies article coverage, RSS entries, dates, routes, search, sitemap and fingerprints. The feed and article pages are generated statically; no client-side News runtime is required.

## Add or revise content

Write public Markdown under `content/en/` with `title`, `description` and `route` frontmatter. Routes are generated as `dist/<route>/index.html`. `scripts/build.mjs` composes pages, while `scripts/site-layout.mjs`, `site-pages.mjs` and `site-data.mjs` own shared layout, homepage and package metadata. `public/assets/` contains the monochrome stylesheet, progressive enhancements, licensed fonts, the untouched approved Rix SVG and a separate monochrome favicon and social variant. Do not edit `dist/` directly.

Documentation paths are stable: Framework content under `/docs/`, including its reference, current-release behavior, compatibility and limitations; PDF under `/libraries/pdf/docs/` and `/libraries/pdf/reference/`; CSV under corresponding CSV paths. Version entry points use each area's `docs/0.1.0/` or `/docs/versions/0.1.0/` pattern. Release histories belong to their component paths. Engineering case studies use `/engineering/`.

Review [DOCUMENTATION.md](DOCUMENTATION.md) before editing public copy and [I18N.md](I18N.md) before localization. Internal evidence and implementation notes stay in `planning/` and are never copied to the published output. Each package has its own repository and release history. Do not update library code or package versions from this site repository.

The published PDF and CSV guide Markdown is maintained under `content/en/libraries/`. The JSON API inventories under `planning/` define exact source identities and reference destinations for the current package artifacts. Update the appropriate inventory and run the coverage checks when changing an API reference. The `planning/build_*guides.py` and `planning/build_library_reference.py` scripts are initial authoring utilities that **overwrite** their generated Markdown; they are not part of a normal website build. Review any regenerated page as edited documentation.

## Deployment

`vercel.json` builds static `dist/` and retains trailing-slash URLs. The canonical host is `www.rixcpp.org`; the apex and the production `rix-site.vercel.app` hostname redirect there. Pushes to `main` use the connected Vercel Git deployment. Review [SEO_MAINTENANCE.md](SEO_MAINTENANCE.md) before publishing new content, and verify the resulting deployment rather than treating a successful push as publication proof.

After the production deployment succeeds, run `npm run check:production` against the public site. This checks representative pages, both host redirects, 404 behavior, assets, and exact sitemap, RSS and search-index agreement with the local final build.
