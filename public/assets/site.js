(() => {
  const language = document.documentElement.lang;
  const copyLabels = language === 'fr'
    ? {copied:'Copié',select:'Sélectionner le texte'}
    : {copied:'Copied',select:'Select text'};

  async function copyText(value) {
    if (navigator.clipboard?.writeText && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(value);
        return true;
      } catch {}
    }
    const field=document.createElement('textarea');
    field.value=value;
    field.setAttribute('aria-hidden','true');
    field.style.position='fixed';
    field.style.left='-9999px';
    document.body.append(field);
    field.select();
    let copied=false;
    try { copied=document.execCommand('copy'); } catch {}
    field.remove();
    return copied;
  }
  document.addEventListener('click',async event => {
    const button=event.target.closest('[data-copy]');
    if (!button) return;
    const original=button.textContent;
    const okay=await copyText(button.dataset.copy);
    button.textContent=okay ? copyLabels.copied : copyLabels.select;
    button.dataset.copyState=okay ? 'success' : 'failed';
    setTimeout(() => { button.textContent=original; delete button.dataset.copyState; },1800);
  });

  const navs=[...document.querySelectorAll('.nav-dropdown,.mobile-nav')];
  document.addEventListener('click',event => {
    for (const nav of navs) if (nav.open && !nav.contains(event.target)) nav.open=false;
  });
  document.addEventListener('keydown',event => {
    if (event.key==='Escape') {
      for (const nav of navs) nav.open=false;
      const input=document.querySelector('#site-query');
      if (document.activeElement?.closest('#search-results')) input?.focus();
    }
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase()==='k') {
      event.preventDefault();
      const input=document.querySelector('#site-query');
      if (input) input.focus();
      else location.assign('/search/#site-query');
    }
  });

  const form=document.querySelector('[data-search-form]');
  if (!form) return;
  const input=form.querySelector('input');
  const results=document.querySelector('#search-results');
  let indexPromise;
  const loadIndex=() => indexPromise ||= fetch('/search-'+language+'.json').then(response => {
    if (!response.ok) throw Error('Search index unavailable');
    return response.json();
  });
  function resultUrl(entry,query) {
    const term=query.toLocaleLowerCase();
    if (!entry.members?.length) return entry.url;
    const match=entry.members.find(member =>
      term===member.name.toLocaleLowerCase() ||
      term===`${entry.title}::${member.name}`.toLocaleLowerCase());
    return match ? entry.url+'#'+match.anchor : entry.url;
  }
  function render(entries,query) {
    results.replaceChildren();
    const summary=document.createElement('p');
    summary.className='search-summary';
    summary.textContent=entries.length+' '+(entries.length===1 ? 'result' : 'results');
    results.append(summary);
    if (!entries.length) {
      const note=document.createElement('p');
      note.textContent='No matching pages.';
      results.append(note);
      return;
    }
    for (const entry of entries) {
      const article=document.createElement('article');
      article.className='search-result';
      const section=document.createElement('span');
      section.className='search-result__section';
      section.textContent=entry.section;
      const anchor=document.createElement('a');
      anchor.href=resultUrl(entry,query);
      anchor.textContent=entry.title;
      const description=document.createElement('p');
      description.textContent=entry.description;
      article.append(section,anchor,description);
      results.append(article);
    }
  }
  async function run(query) {
    const words=query.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
    if (!words.length) {
      results.innerHTML='<p>Enter a term to search the site. You can also browse the <a href="/docs/">Framework documentation</a> or <a href="/libraries/">library directory</a>.</p>';
      return;
    }
    const index=await loadIndex();
    const matches=index.map(entry => {
      const haystack=`${entry.title} ${entry.description} ${entry.body} ${entry.terms}`.toLocaleLowerCase();
      if (!words.every(word=>haystack.includes(word))) return null;
      const title=entry.title.toLocaleLowerCase();
      const normalized=query.toLocaleLowerCase();
      const packageRoute=normalized.startsWith('rixcpp/') ? '/libraries/'+normalized.slice(7)+'/' : '';
      const score=(entry.url===packageRoute ? 20 : 0)+
        (packageRoute && entry.url.startsWith(packageRoute) ? 4 : 0)+
        (title===normalized ? 10 : 0)+
        (title.includes(normalized) ? 4 : 0)+
        (entry.description.toLocaleLowerCase().includes(normalized) ? 3 : 0)+
        (entry.terms.toLocaleLowerCase().includes(normalized) ? 2 : 0);
      return {entry,score};
    }).filter(Boolean).sort((a,b)=>b.score-a.score || a.entry.title.localeCompare(b.entry.title)).slice(0,35).map(x=>x.entry);
    render(matches,query);
  }
  let timer;
  input.addEventListener('input',() => {
    clearTimeout(timer);
    timer=setTimeout(() => run(input.value).catch(() => { results.textContent='Search is temporarily unavailable.'; }),100);
  });
  form.addEventListener('submit',event => {
    event.preventDefault();
    const query=input.value.trim();
    history.replaceState(null,'',query ? '?q='+encodeURIComponent(query) : location.pathname);
    run(query).catch(() => { results.textContent='Search is temporarily unavailable.'; });
  });
  input.addEventListener('keydown',event => {
    if (event.key==='ArrowDown') {
      const first=results.querySelector('.search-result a');
      if (first) { event.preventDefault(); first.focus(); }
    }
  });
  results.addEventListener('keydown',event => {
    if (event.key!=='ArrowDown' && event.key!=='ArrowUp') return;
    const links=[...results.querySelectorAll('.search-result a')];
    const index=links.indexOf(document.activeElement);
    if (index<0) return;
    event.preventDefault();
    const next=event.key==='ArrowDown' ? links[index+1] : links[index-1];
    (next || input).focus();
  });
  const initial=new URLSearchParams(location.search).get('q') || '';
  input.value=initial;
  if (initial) run(initial).catch(() => { results.textContent='Search is temporarily unavailable.'; });
  if (location.hash==='#site-query') input.focus();
})();
