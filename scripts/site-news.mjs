const escapeHtml = value => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;')
  .replaceAll('>', '&gt;').replaceAll('"', '&quot;');

export function newsArticles(documents) {
  const articles = documents.filter(({ meta, locale }) =>
    locale === 'en' && meta.route.startsWith('/news/') && meta.route !== '/news/');
  const orders = new Set();
  for (const article of articles) {
    const { meta } = article;
    const date = new Date(`${meta.published}T00:00:00Z`);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(meta.published || '') ||
        Number.isNaN(date.valueOf()) || date.toISOString().slice(0, 10) !== meta.published ||
        !meta.category || !meta.author || !/^\d+$/.test(meta.order || '') ||
        orders.has(`${meta.published}:${meta.order}`)) {
      throw Error(`Invalid News metadata: ${meta.route}`);
    }
    orders.add(`${meta.published}:${meta.order}`);
  }
  return articles.sort((left, right) => right.meta.published.localeCompare(left.meta.published) ||
    Number(left.meta.order) - Number(right.meta.order));
}

export function newsDate(isoDate, locale = 'en') {
  return new Intl.DateTimeFormat(locale, {
    year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC'
  }).format(new Date(`${isoDate}T00:00:00Z`));
}

export function newsIndex(articles) {
  const items = articles.map(({ meta }) => `<li>
    <div class="news-item__meta"><time datetime="${meta.published}">${newsDate(meta.published)}</time><span>${escapeHtml(meta.category)}</span></div>
    <h2><a href="${meta.route}">${escapeHtml(meta.title)}</a></h2>
    <p>${escapeHtml(meta.description)}</p>
  </li>`).join('');
  return `<h1 id="news">News</h1><p>Announcements, releases and engineering articles from Rix.cpp.</p>
    <ol class="news-list">${items}</ol><p><a href="/news/feed.xml">Subscribe to the RSS feed</a></p>`;
}

export function newsFeed(articles, origin) {
  const items = articles.map(({ meta }) => {
    const url = `${origin}${meta.route}`;
    const date = new Date(`${meta.published}T00:00:00Z`).toUTCString();
    return `<item><title>${escapeHtml(meta.title)}</title><link>${url}</link>` +
      `<guid isPermaLink="true">${url}</guid><pubDate>${date}</pubDate>` +
      `<category>${escapeHtml(meta.category)}</category>` +
      `<description>${escapeHtml(meta.description)}</description></item>`;
  }).join('');
  return `<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>` +
    `<title>Rix.cpp News</title><link>${origin}/news/</link>` +
    `<description>Official Rix.cpp announcements, releases and engineering articles.</description>` +
    `<language>en</language>${items}</channel></rss>`;
}
