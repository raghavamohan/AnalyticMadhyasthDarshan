/* Progressive reader enhancement. No accounts, network calls or third-party storage. */
(() => {
  'use strict';
  const cleanText = value => String(value || '').replace(/\s+/g, ' ').trim().normalize('NFC');
  const bounded = (value, max) => typeof value === 'string' ? value.slice(0, max) : '';
  function preferences(raw) {
    const p = raw && typeof raw === 'object' ? raw : {};
    return {
      fontSize: [16,18,20,22,24].includes(p.fontSize) ? p.fontSize : 18,
      lineHeight: [1.5,1.75,2].includes(p.lineHeight) ? p.lineHeight : 1.75,
      width: [56,68,80].includes(p.width) ? p.width : 68,
      sidebar: typeof p.sidebar === 'boolean' ? p.sidebar : true,
    };
  }
  function passageKey(text) {
    let a = 2166136261, b = 2246822519;
    for (const character of cleanText(text)) {
      const code = character.codePointAt(0);
      a = Math.imul(a ^ code, 16777619);
      b = Math.imul(b ^ code, 3266489917);
    }
    return 'reader-p-' + (a >>> 0).toString(16).padStart(8,'0') + (b >>> 0).toString(16).padStart(8,'0');
  }
  function cursor(raw) {
    if (!raw || typeof raw !== 'object' || typeof raw.anchor !== 'string' || !raw.anchor
        || raw.anchor.length > 400 || !Number.isFinite(raw.fraction)) return null;
    return { anchor: raw.anchor, heading: bounded(raw.heading,400), quote: bounded(raw.quote,160),
      label: bounded(raw.label,200), fraction: Math.max(0,Math.min(1,raw.fraction)),
      ...(typeof raw.subheading === 'string' && raw.subheading ? { subheading: bounded(raw.subheading,400) } : {}),
      // When the place was saved, so the studies page can offer the latest one.
      ...(Number.isFinite(raw.at) && raw.at > 0 ? { at: raw.at } : {}) };
  }
  function state(raw) {
    if (!raw || raw.version !== 1 || !Array.isArray(raw.bookmarks)) throw new Error('Unrecognized reading data');
    const seen = new Set();
    return { version: 1, position: cursor(raw.position), bookmarks: raw.bookmarks.slice(0,100).flatMap(mark => {
      const place = cursor(mark?.place);
      if (!place || !/^[a-z0-9-]{1,64}$/i.test(mark.id || '') || seen.has(mark.id)) return [];
      seen.add(mark.id);
      return [{ id: mark.id, name: bounded(mark.name,80) || place.label || 'Saved place', place }];
    }) };
  }
  function resolvePlace(place, passages, headings) {
    if (!place) return null;
    const exact = passages.find(item => item.id === place.anchor
      && (!place.heading || item.heading === place.heading)
      && (!place.quote || item.text.includes(place.quote)));
    if (exact) return { item: exact, fraction: place.fraction, changed: false };
    // Only an unambiguous excerpt in its original section can recover a changed
    // paragraph. Otherwise open the saved heading and tell the reader why.
    const matching = place.quote.length >= 24 ? passages.filter(item => item.heading === place.heading
      && (!place.subheading || item.subheading === place.subheading) && item.text.includes(place.quote)) : [];
    if (matching.length === 1) return { item: matching[0], fraction: 0, changed: true };
    const section = headings.find(item => item.id === place.subheading) || headings.find(item => item.id === place.heading);
    return section ? { item: section, fraction: 0, changed: true } : null;
  }
  function lastBefore(items, y) {
    let lo = 0, hi = items.length - 1, answer = -1;
    while (lo <= hi) {
      const mid = (lo + hi) >> 1;
      if (items[mid].top <= y) { answer = mid; lo = mid + 1; } else hi = mid - 1;
    }
    return answer;
  }
  function readingIndex(items, y) {
    // Heading geometry is fractional, while scrolling and focus can round the
    // landing position. Treat headings within 2 CSS pixels as already reached
    // so Next cannot keep selecting the heading we just opened.
    return lastBefore(items,y + 2);
  }
  function passagePlace(item, headings, fraction = 0) {
    if (!item) return null;
    const subheading = item.subheading || item.heading;
    return { anchor: item.id, heading: item.heading, subheading, quote: item.text.slice(0,160),
      label: headings.find(h => h.id === subheading)?.text || 'Introduction',
      fraction: Math.max(0,Math.min(1,fraction)) };
  }
  const STAGE_META = {
    1: { domain: 'Human', question: 'Is a human only a body?', core: 'Why-Humans-Are-Not-Just-Material', nextStage: 2, nextDomain: 'Existence',
      summary: 'Tests whether a human is exhausted by the physical body or is a conscious self (jeevan) acting through the body.' },
    2: { domain: 'Existence', question: 'What exists — and where do humans stand in it?', core: 'The-Ontology-of-Coexistence', nextStage: 3, nextDomain: 'Knowledge',
      summary: 'Examines existence as coexistence (satta and active units across four orders) and human beings as the knowledge order.' },
    3: { domain: 'Knowledge', question: 'What must the knower know — and how is it realised?', core: 'The-Epistemology-of-Coexistence', nextStage: 4, nextDomain: 'Value',
      summary: 'Examines how systematic study (adhyayan) moves from verbal information to direct realisation (anubhav) and lived conduct.' },
    4: { domain: 'Value', question: 'What makes value and relationship definite?', core: 'Axiology-Value-Theory', nextStage: 5, nextDomain: 'Living',
      summary: 'Examines how awakening shifts evaluation from sensory pleasure and gain (priya–hita–labh) to definite relationship and justice.' },
    5: { domain: 'Living', question: 'How is coexistence lived in prosperity and society?', core: 'How-Undivided-Society-Is-Established', nextStage: 1, nextDomain: 'Human',
      summary: 'Examines how understanding and sufficiency (samriddhi) replace blind accumulation across family, cyclical economics, and undivided society.' },
    0: { domain: 'Across the path', question: 'Can the pieces form a coherent framework?', core: 'A-State-Dynamic-Model-Of-Coexistence', nextStage: 1, nextDomain: 'Human',
      summary: 'Synthesizes unit activity, jeevan faculties, values, and universal human order across all five stages of the study path.' },
  };
  const SLUG_STAGE = {
    'Why-Humans-Are-Not-Just-Material': 1, 'Artificial-Intelligence-And-Coexistence': 1, 'Philosophy-Of-Mind-And-Jeevan': 1,
    'Chitta-Brain-And-Memory': 1, 'Death-Continuity-And-Rebirth': 1,
    'The-Ontology-of-Coexistence': 2, 'Nature-Of-Time': 2, 'Nature-Ecology-And-Right-Use': 2, 'God-Divinity-And-The-Sacred': 2,
    'The-Epistemology-of-Coexistence': 3, 'Spiritual-Practice-And-Realization': 3, 'Methodology-And-Hermeneutics': 3,
    'Work-Action-And-Karma': 3, 'Free-Will-Choice-And-Agency': 3, 'Language-Meaning-And-Definition': 3,
    'Axiology-Value-Theory': 4, 'Ethics-And-Morals-In-Human-Beings': 4, 'Family-Relationships-And-Values': 4, 'Aesthetics': 4,
    'How-Undivided-Society-Is-Established': 5, 'Prosperity-Economics-And-Right-Use': 5, 'How-To-Form-Self-Sustaining-Organizations': 5,
    'Human-Behavior-And-Society': 5, 'Education-And-Sanskar': 5, 'Governance-Justice-And-Undivided-Society': 5, 'Health-Body-And-Restraint': 5,
    'A-State-Dynamic-Model-Of-Coexistence': 0, 'Science-Technology-And-Human-Purpose': 0,
  };
  function readingMinutes(items) {
    if (!Array.isArray(items) || !items.length) return 0;
    let words = 0;
    for (const item of items) {
      const tag = item?.node?.tagName || '';
      if (/^(H[1-6]|TABLE|PRE)$/.test(tag)) continue;
      const text = cleanText(item?.text || '');
      if (text) words += text.split(' ').length;
    }
    return words > 0 ? Math.max(1, Math.round(words / 220)) : 0;
  }
  function studyStageInfo(pathname) {
    const match = String(pathname || '').match(/(?:^|\/)(?:Studies|Applications)\/([^/]+)\/([^/?#]+)\.html$/i);
    if (!match) return null;
    const [, slug, fileStem] = match;
    const stage = SLUG_STAGE[slug];
    if (stage === undefined) return null;
    const meta = STAGE_META[stage];
    const isCompanion = fileStem.toLowerCase() !== slug.toLowerCase();
    const isCore = meta.core === slug && !isCompanion;
    const companion = /^five-minute-version-/i.test(fileStem) ? 'Five-minute version' : 'Companion note';
    const label = stage > 0
      ? `Stage ${stage} of 5 · ${meta.domain}${isCompanion ? ` · ${companion}` : (isCore ? ' · Core study' : '')}`
      : `Across all 5 stages · ${isCompanion ? companion : 'Formal synthesis'}`;
    const stageHref = stage > 0 ? `../index.html?stage=${stage}#path-study-${slug}` : `../index.html#path-study-${slug}`;
    const nextHref = `../index.html?stage=${meta.nextStage}#path-stage-${meta.nextStage}`;
    return { slug, isCompanion, isCore, stage, domain: meta.domain, label, question: meta.question,
      summary: meta.summary, stageHref, nextStage: meta.nextStage, nextDomain: meta.nextDomain, nextHref };
  }
  // Pages that offer "Was anything unclear?"; the server accepts the same addresses.
  function unclearPage(pathname) {
    return /^\/(?:Studies|Applications)\/[A-Za-z0-9][A-Za-z0-9-]*\/[A-Za-z0-9][A-Za-z0-9._-]*\.html$/.test(pathname) ? pathname : '';
  }
  const Core = { preferences, passageKey, cursor, state, resolvePlace, lastBefore, readingIndex, passagePlace, readingMinutes, studyStageInfo, unclearPage };
  if (typeof module !== 'undefined' && module.exports) module.exports = Core;
  if (typeof document === 'undefined') return;

  const root = document.documentElement, main = document.getElementById('main');
  const tools = document.getElementById('reader-tools'), opener = document.getElementById('reader-open');
  if (!main || !tools || !opener || typeof tools.show !== 'function') return;
  const $ = id => document.getElementById(id);
  const wide = matchMedia('(min-width: 1180px)'), system = matchMedia('(prefers-color-scheme: dark)');
  const preferenceKey = 'amd-reader-prefs-v1', documentKey = 'amd-reader-v1:' + location.pathname;
  const emptyState = () => ({ version: 1, position: null, bookmarks: [] });
  let model = emptyState(), prefs = preferences(null), corrupt = false, storageAvailable = true;
  let messageTimer, saveTimer, geometryTimer, pendingPlace = null, frame = 0, editId = null, tracking = false;
  let clickedPassage = null, clickedScrollY = 0, previewPlace = null;
  const placeListeners = new Set();
  function message(text, permanent = false) {
    clearTimeout(messageTimer);
    $('reader-message').textContent = text;
    $('reader-message').hidden = !text;
    if (!permanent) messageTimer = setTimeout(() => { $('reader-message').hidden = true; }, 6000);
  }
  function storageFailure() {
    storageAvailable = false;
    $('reader-storage-hint').textContent = 'Browser storage is unavailable. Changes last for this visit only.';
  }
  function read(key) {
    try { return localStorage.getItem(key); } catch (_) { storageFailure(); return null; }
  }
  function write(key, value) {
    if (!storageAvailable) return false;
    try {
      if (value === null) localStorage.removeItem(key); else localStorage.setItem(key,value);
      return true;
    } catch (_) { storageFailure(); return false; }
  }
  try { prefs = preferences(JSON.parse(read(preferenceKey) || '{}')); } catch (_) { /* defaults */ }
  const rawState = read(documentKey);
  if (rawState) {
    try {
      if (rawState.length > 200000) throw new Error('Reading data is too large');
      model = state(JSON.parse(rawState));
    } catch (_) {
      corrupt = true;
      $('reader-storage-hint').textContent = 'Saved reading data could not be read. Clear this study’s saved places to reset it.';
    }
  }
  function updateState(change) {
    // Merge the latest value so an autosave cannot erase bookmarks from another tab.
    if (!corrupt && storageAvailable) {
      const latest = read(documentKey);
      if (storageAvailable) {
        try {
          if (latest && latest.length > 200000) throw new Error('Reading data is too large');
          model = latest ? state(JSON.parse(latest)) : emptyState();
        } catch (_) { corrupt = true; }
      }
    }
    change(model);
    return !corrupt && write(documentKey,JSON.stringify(model));
  }
  function savePreferences() { write(preferenceKey,JSON.stringify(prefs)); }
  function applyPreferences() {
    root.style.setProperty('--reader-font',prefs.fontSize + 'px');
    root.style.setProperty('--reader-line',prefs.lineHeight);
    root.style.setProperty('--reader-width',prefs.width + 'ch');
    $('reader-font-size').value = String(prefs.fontSize);
    $('reader-line-height').value = String(prefs.lineHeight);
    $('reader-column-width').value = String(prefs.width);
  }
  function paintTheme() {
    const chosen = root.dataset.theme;
    const active = chosen || (system.matches ? 'dark' : 'light');
    const next = active === 'dark' ? 'light' : 'dark';
    $('reader-color-theme').value = chosen || 'system';
    $('study-theme-toggle').setAttribute('aria-label','Switch to ' + next + ' theme');
    $('study-theme-toggle').querySelector('span').textContent = next === 'dark' ? 'Dark' : 'Light';
  }
  function setTheme(theme) {
    if (!['light','dark','sepia'].includes(theme)) {
      delete root.dataset.theme;
      write('amd-theme',null);
    } else { root.dataset.theme = theme; write('amd-theme',theme); }
    paintTheme();
  }
  applyPreferences(); paintTheme();
  $('reader-color-theme').addEventListener('change',event => setTheme(event.target.value));
  $('study-theme-toggle').addEventListener('click',() => {
    const active = root.dataset.theme || (system.matches ? 'dark' : 'light');
    setTheme(active === 'dark' ? 'light' : 'dark');
  });
  system.addEventListener('change',paintTheme);

  const headingNodes = [...main.querySelectorAll('h2,h3,h4')];
  let section = '';
  const headings = headingNodes.map(node => {
    // Some deeper headings have no generated anchor. Give those a stable reader
    // anchor so their passages can be labelled and recovered at the same depth.
    if (!node.id) {
      const base = passageKey('heading\n' + section + '\n' + node.textContent).replace('reader-p-','reader-h-');
      let id = base, count = 1;
      while (document.getElementById(id)) id = base + '-' + (++count);
      node.id = id;
    }
    if (node.tagName === 'H2') section = node.id;
    return { id: node.id, node, text: cleanText(node.textContent), heading: section, subheading: node.id, top: 0 };
  });
  const sections = headings.filter(item => item.node.tagName === 'H2');
  const passages = [], counts = new Map();
  section = '';
  let subheading = '';
  for (const node of main.querySelectorAll('h2[id],h3[id],h4[id],p,li,table,pre,.mermaid')) {
    if (node.closest('.study-toc,.study-reading-key') || node.parentElement.closest('li,table,pre,.mermaid')) continue;
    if (node.tagName === 'H2') section = node.id;
    if (/^H[234]$/.test(node.tagName)) subheading = node.id;
    const text = cleanText(node.dataset.readerSource || node.textContent) || cleanText(node.querySelector('img')?.getAttribute('alt'));
    if (!text) continue;
    if (!node.id) {
      const key = passageKey(section + '\n' + text), count = (counts.get(key) || 0) + 1;
      counts.set(key,count);
      let id = key + (count === 1 ? '' : '-' + count);
      while (document.getElementById(id)) id += '-p';
      node.id = id;
    }
    node.dataset.readerPassage = '';
    // Keep the major heading in the stable passage ID and legacy storage contract.
    passages.push({ id: node.id, node, text, heading: section, subheading, top: 0, height: 0 });
  }
  const toolbar = document.querySelector('.study-toolbar');
  const back = toolbar.querySelector('.study-toolbar-back');
  const origin = new URLSearchParams(location.search);
  if (back && origin.get('from') === 'start-here' && /^[1-5]$/.test(origin.get('stage') || '')) {
    const destination = new URL(back.href);
    destination.searchParams.set('stage',origin.get('stage'));
    destination.hash = destination.hash.replace(/^#study-/, '#path-study-');
    back.href = destination.href;
    back.textContent = 'Back to Start here';
    back.classList.add('reader-from-path');
    back.title = 'Return to this study in Start here';
    back.setAttribute('aria-label',back.title);
  }
  const more = toolbar.querySelector('.study-toolbar-more');
  document.addEventListener('click',event => { if (more?.open && !more.contains(event.target)) more.open = false; });
  more?.addEventListener('keydown',event => {
    if (event.key === 'Escape' && more.open) { event.preventDefault(); event.stopPropagation(); more.open = false; more.querySelector('summary').focus({ preventScroll: true }); }
  });
  const feedback = toolbar.querySelector('.study-toolbar-feedback');
  function prepareFeedback() {
    if (!feedback) return;
    const place = currentPlace();
    const section = headings.find(item => item.id === (place?.subheading || place?.heading));
    const source = new URL(document.querySelector('link[rel="canonical"]')?.href || location.pathname,location.origin);
    source.hash = section?.id || '';
    const href = new URL(feedback.href);
    href.searchParams.set('location',source.href + (section ? ' — ' + section.text : ' — Introduction'));
    feedback.href = href.href;
  }
  more?.addEventListener('toggle',() => {
    if (more.open) { if (tools.open && !wide.matches) closePanel(false,false); prepareFeedback(); }
  });
  feedback?.addEventListener('click',prepareFeedback);
  feedback?.addEventListener('contextmenu',prepareFeedback);
  function prepareDiscuss(link) {
    const url = new URL(link.getAttribute('href') || link.href, location.href);
    const place = currentPlace();
    url.hash = place?.anchor || '';
    link.href = url.pathname + url.search + url.hash;
  }
  document.addEventListener('click', event => {
    const link = event.target.closest('.study-toolbar-discuss');
    if (link) prepareDiscuss(link);
  }, true);
  document.addEventListener('contextmenu', event => {
    const link = event.target.closest('.study-toolbar-discuss');
    if (link) prepareDiscuss(link);
  }, true);
  const marker = () => toolbar.offsetHeight + 12;
  function capture() {
    const y = scrollY + marker(), item = passages[Math.max(0,readingIndex(passages,y))];
    return passagePlace(item,headings,item ? (y - item.top) / Math.max(1,item.height) : 0);
  }
  function currentPlace() { return clickedPassage ? passagePlace(clickedPassage,headings) : capture(); }
  function updatePlaceTools() {
    updateBookmarkPreview();
    for (const listener of placeListeners) listener();
  }
  main.addEventListener('click',event => {
    const node = event.target.closest('[data-reader-passage]');
    clickedPassage = passages.find(item => item.node === node) || null;
    clickedScrollY = scrollY;
    updatePlaceTools();
  });
  function measure() {
    root.style.setProperty('--study-toolbar-height',toolbar.offsetHeight + 'px');
    root.style.setProperty('--reader-toolbar-bottom',toolbar.getBoundingClientRect().bottom + 'px');
    for (const item of [...headings,...passages]) {
      const rect = item.node.getBoundingClientRect();
      item.top = rect.top + scrollY; item.height = rect.height;
    }
    updatePosition();
  }
  function scheduleMeasure(place = null) {
    if (place) pendingPlace = place;
    clearTimeout(geometryTimer);
    geometryTimer = setTimeout(() => {
      geometryTimer = null;
      const restore = pendingPlace; pendingPlace = null;
      measure();
      if (restore) go(restore,{ focus: false, history: false, announce: false, preserveBookmarkTarget: true });
      if (clickedPassage) clickedScrollY = scrollY;
    },50);
  }
  function startTracking() {
    tracking = true;
    if (!$('reader-resume').hidden) { $('reader-resume').hidden = true; scheduleMeasure(); }
  }
  function persistPosition() {
    if (tracking) { const place = capture(); if (place) updateState(data => { data.position = { ...place, at: Date.now() }; }); }
  }
  function go(place, options = {}) {
    const { focus = true, history: useHistory = true, announce = true, preserveBookmarkTarget = false } = options;
    const found = resolvePlace(place,passages,headings);
    if (!found) { if (announce) message('This passage is no longer available. Choose a section from Contents.'); return false; }
    if (!preserveBookmarkTarget) clickedPassage = null;
    const target = found.item.node;
    if (useHistory) { startTracking(); history.pushState(null,'','#' + encodeURIComponent(found.item.id)); }
    clearTimeout(geometryTimer); geometryTimer = null; pendingPlace = null;
    // Refresh after the resume banner or drawer changes the layout.
    measure();
    scrollTo({ top: Math.max(0,target.getBoundingClientRect().top + scrollY + found.fraction * target.getBoundingClientRect().height - marker()), behavior: 'instant' });
    if (focus) { target.tabIndex = -1; target.focus({ preventScroll: true }); }
    if (clickedPassage) clickedScrollY = scrollY;
    updatePosition();
    if (useHistory) persistPosition();
    if (announce && found.changed) message('The text has changed. Opened the closest saved passage or section.');
    return true;
  }
  function visitHeading(item) {
    if (!item) return;
    if (!wide.matches) closePanel(false,false);
    go(passagePlace(item,headings));
  }
  const outlineLinks = new Map(), groups = new Map();
  let currentGroup = null, activeId = '', activeSection = '', currentIndex = -2, sectionIndex = -2;
  for (const item of headings) {
    if (item.node.tagName === 'H2' || !currentGroup) {
      const group = document.createElement('div'); group.className = 'reader-outline-group';
      const row = document.createElement('div'); row.className = 'reader-outline-row';
      const children = document.createElement('div'); children.className = 'reader-outline-children'; children.hidden = true;
      const toggle = document.createElement('button'); toggle.type = 'button'; toggle.textContent = '+';
      toggle.setAttribute('aria-label','Show subsections for ' + item.text); toggle.setAttribute('aria-expanded','false');
      toggle.hidden = true;
      toggle.addEventListener('click',() => setGroup(item.heading,!children.hidden ? false : true));
      group.append(row,children); $('reader-outline').append(group);
      currentGroup = { row,children,toggle,title:item.text,first:item.id };
      groups.set(item.heading,currentGroup);
    }
    const link = document.createElement('a'); link.href = '#' + encodeURIComponent(item.id); link.textContent = item.text;
    if (item.node.dataset.depth) link.dataset.depth = item.node.dataset.depth;
    link.addEventListener('click',event => { event.preventDefault(); visitHeading(item); });
    if (currentGroup.first === item.id) currentGroup.row.append(link,currentGroup.toggle);
    else { currentGroup.children.append(link); currentGroup.toggle.hidden = false; }
    outlineLinks.set(item.id,link);
  }
  if (!headings.length) $('reader-outline').textContent = 'This note has no section headings.';
  function setGroup(id, open) {
    const group = groups.get(id); if (!group) return;
    group.children.hidden = !open; group.toggle.textContent = open ? '−' : '+';
    group.toggle.setAttribute('aria-expanded',String(open));
    group.toggle.setAttribute('aria-label',(open ? 'Hide' : 'Show') + ' subsections for ' + group.title);
  }
  function navLink(id, item, label) {
    const link = $(id); link.textContent = label;
    link.classList.toggle('is-disabled',!item); link.setAttribute('aria-disabled',String(!item));
    if (item) { link.href = '#' + encodeURIComponent(item.id); link.title = item.text; }
    else { link.removeAttribute('href'); link.removeAttribute('title'); }
  }
  function updateProgress() {
    const meter = $('reader-progress'), bar = $('reader-progress-bar');
    if (!meter || !bar) return;
    const max = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    const pct = Math.max(0, Math.min(100, Math.round((scrollY / max) * 100)));
    bar.style.width = pct + '%';
    meter.setAttribute('aria-valuenow', String(pct));
  }
  const compactQuery = matchMedia('(max-width: 640px)');
  let lastCompactY = 0;
  function updateCompact() {
    if (!compactQuery.matches || scrollY < 12) {
      root.removeAttribute('data-reader-compact');
      lastCompactY = scrollY;
      return;
    }
    if (scrollY > lastCompactY + 8) root.setAttribute('data-reader-compact','');
    else if (scrollY < lastCompactY - 4) root.removeAttribute('data-reader-compact');
    lastCompactY = scrollY;
  }
  compactQuery.addEventListener('change',() => { if (!compactQuery.matches) root.removeAttribute('data-reader-compact'); });
  function updatePosition() {
    const y = scrollY + marker(), index = readingIndex(headings,y), major = readingIndex(sections,y);
    const current = headings[index];
    if (index !== currentIndex) {
      currentIndex = index;
      $('reader-current').textContent = (major >= 0 ? `§ ${major + 1} / ${sections.length} · ` : '') + (current?.text || 'Introduction');
      $('reader-current').title = current?.text || 'Introduction';
    }
    if (major !== sectionIndex) {
      sectionIndex = major;
      navLink('study-section-prev',major > 0 ? sections[major - 1] : null,'← Previous');
      navLink('study-section-next',sections[major + 1],'Next →');
    }
    if ((current?.id || '') !== activeId) {
      outlineLinks.get(activeId)?.removeAttribute('aria-current');
      activeId = current?.id || '';
      const link = outlineLinks.get(activeId); link?.setAttribute('aria-current','location');
      if ((current?.heading || '') !== activeSection) {
        activeSection = current?.heading || '';
        for (const id of groups.keys()) setGroup(id,id === activeSection);
      }
      const panel = $('reader-contents');
      if (link && tools.open && !panel.hidden && !tools.contains(document.activeElement) && !tools.matches(':hover')) {
        const bounds = panel.getBoundingClientRect(), rect = link.getBoundingClientRect();
        if (rect.top < bounds.top || rect.bottom > bounds.bottom) panel.scrollTop += rect.top - bounds.top - 20;
      }
    }
    updatePlaceTools();
    updateProgress();
  }
  $('study-section-prev').addEventListener('click',event => {
    event.preventDefault(); const i = readingIndex(sections,scrollY + marker()); if (i > 0) visitHeading(sections[i - 1]);
  });
  $('study-section-next').addEventListener('click',event => {
    event.preventDefault(); visitHeading(sections[readingIndex(sections,scrollY + marker()) + 1]);
  });
  window.addEventListener('scroll',() => {
    // Opening the sidebar can shift the page before its layout is restored.
    // That movement must not discard the passage the reader just chose.
    if (clickedPassage && !geometryTimer && Math.abs(scrollY - clickedScrollY) > 2) clickedPassage = null;
    updateCompact();
    if (!frame) frame = requestAnimationFrame(() => { frame = 0; updatePosition(); });
    clearTimeout(saveTimer); saveTimer = setTimeout(persistPosition,700);
  },{ passive: true });
  for (const type of ['wheel','touchmove','keydown']) document.addEventListener(type,event => {
    if (tools.contains(event.target)) return;
    if (type === 'keydown' && (event.target.closest?.('input,textarea,select')
        || !['ArrowDown','ArrowUp','PageDown','PageUp','Home','End',' '].includes(event.key)
        || (event.key === ' ' && event.target.closest?.('button')))) return;
    pendingPlace = null;
    clickedPassage = null;
    updatePlaceTools();
    startTracking();
  },{ passive: true });
  window.addEventListener('pagehide',persistPosition);
  document.addEventListener('visibilitychange',() => { if (document.hidden) persistPosition(); });
  window.addEventListener('resize',() => scheduleMeasure());
  new ResizeObserver(() => scheduleMeasure()).observe(main);
  new ResizeObserver(() => scheduleMeasure()).observe(toolbar);
  document.fonts?.ready.then(() => scheduleMeasure());

  function selectTab(name, focus = false) {
    for (const tab of tools.querySelectorAll('[role="tab"]')) {
      const chosen = tab.id === 'reader-tab-' + name;
      tab.setAttribute('aria-selected',String(chosen)); tab.tabIndex = chosen ? 0 : -1;
      $(tab.getAttribute('aria-controls')).hidden = !chosen;
      if (chosen && focus) tab.focus();
    }
    if (name === 'bookmarks') { updateBookmarkPreview(); $('reader-bookmarks').scrollTop = 0; }
  }
  const tabs = [...tools.querySelectorAll('[role="tab"]')];
  for (const [index,tab] of tabs.entries()) {
    tab.addEventListener('click',() => selectTab(tab.id.replace('reader-tab-','')));
    tab.addEventListener('keydown',event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      if (next !== undefined) { event.preventDefault(); selectTab(tabs[next].id.replace('reader-tab-',''),true); }
    });
  }
  const backdrop = $('reader-tools-backdrop');
  let coveredContent = [];
  function openPanel(user = true, focusTools = true) {
    const place = capture();
    if (!tools.open) {
      root.style.setProperty('--reader-toolbar-bottom',toolbar.getBoundingClientRect().bottom + 'px');
      // A modal dialog makes the toolbar inert. Use a drawer below it so the
      // same disclosure remains clickable to close, including on phones.
      if (wide.matches) { tools.setAttribute('open',''); root.dataset.readerPanel = 'open'; }
      else {
        tools.show();
        root.dataset.readerOverlay = ''; backdrop.hidden = false;
        coveredContent = [main,$('reader-resume'),...document.querySelectorAll('.reader-opening,#reader-unclear,#study-companions,.reader-ending')].map(node => ({node,inert:node.inert}));
        coveredContent.forEach(({node}) => { node.inert = true; });
      }
    }
    if (more) more.open = false;
    $('reader-selection-tools').hidden = true;
    opener.setAttribute('aria-expanded','true');
    opener.title = 'Hide contents and study tools';
    if (user) {
      if (wide.matches) { prefs.sidebar = true; savePreferences(); }
      if (focusTools) tools.querySelector('[role="tab"][aria-selected="true"]').focus({ preventScroll: true });
      else opener.focus({ preventScroll: true });
      if (!$('reader-bookmarks').hidden && !editId) $('reader-bookmarks').scrollTop = 0;
    }
    scheduleMeasure(wide.matches && scrollY > 0 ? place : null);
  }
  function closePanel(returnFocus = true, remember = true) {
    const place = capture(), wasWide = root.dataset.readerPanel === 'open';
    tools.close(); delete root.dataset.readerPanel; delete root.dataset.readerOverlay;
    backdrop.hidden = true;
    coveredContent.forEach(({node,inert}) => { node.inert = inert; }); coveredContent = [];
    opener.setAttribute('aria-expanded','false');
    opener.title = 'Show contents and study tools';
    if (remember && wide.matches) { prefs.sidebar = false; savePreferences(); }
    if (returnFocus) opener.focus({ preventScroll: true });
    scheduleMeasure(wasWide && scrollY > 0 ? place : null);
  }
  opener.addEventListener('click',() => tools.open ? closePanel() : openPanel(true,false));
  $('reader-close').addEventListener('click',() => closePanel());
  backdrop.addEventListener('click',() => closePanel());
  tools.addEventListener('cancel',event => { event.preventDefault(); closePanel(); });
  document.addEventListener('keydown',event => {
    if (event.key === 'Escape' && !event.defaultPrevented && tools.open && !document.querySelector('dialog:modal')) { event.preventDefault(); closePanel(); }
  });
  wide.addEventListener('change',() => { closePanel(false,false); if (wide.matches && prefs.sidebar && !root.hasAttribute('data-reader-focus')) openPanel(false); });
  for (const [id,field] of [['reader-font-size','fontSize'],['reader-line-height','lineHeight'],['reader-column-width','width']]) {
    $(id).addEventListener('change',event => {
      const place = capture(); prefs = preferences({ ...prefs,[field]: Number(event.target.value) });
      applyPreferences(); savePreferences(); scheduleMeasure(place);
    });
  }
  $('reader-reset-display').addEventListener('click',() => {
    const place = capture(); prefs = preferences({ sidebar:prefs.sidebar });
    applyPreferences(); savePreferences(); setTheme('system'); scheduleMeasure(place);
  });

  const bookmarkForm = $('reader-bookmark-form');
  const bookmarkPreview = document.createElement('div'); bookmarkPreview.className = 'reader-bookmark-preview';
  const previewContext = document.createElement('p'); previewContext.className = 'reader-helper';
  const previewSection = document.createElement('strong'); previewSection.id = 'reader-bookmark-section';
  previewSection.setAttribute('role','status'); previewSection.setAttribute('aria-live','polite');
  const previewQuote = document.createElement('p'); previewQuote.id = 'reader-bookmark-quote'; previewQuote.className = 'reader-bookmark-excerpt';
  const previewHint = document.createElement('p'); previewHint.className = 'reader-helper';
  previewHint.textContent = 'Click a passage to choose it. Scroll to follow your reading position.';
  bookmarkPreview.append(previewContext,previewSection,previewQuote,previewHint); bookmarkForm.prepend(bookmarkPreview);
  bookmarkForm.querySelector('label').textContent = 'Name (optional)';
  bookmarkForm.querySelector('[type="submit"]').setAttribute('aria-describedby','reader-bookmark-section reader-bookmark-quote');
  function updateBookmarkPreview() {
    previewPlace = editId ? model.bookmarks.find(mark => mark.id === editId)?.place
      : currentPlace();
    const label = previewPlace?.label || 'Introduction', excerpt = previewPlace?.quote || '';
    const quote = excerpt === label ? 'At this heading' : excerpt + (excerpt.length === 160 ? '…' : '');
    const context = editId ? 'Saved place' : clickedPassage ? 'Will bookmark · Clicked passage' : 'Will bookmark · Reading position';
    // Avoid repeated live-region announcements while scrolling within a passage.
    if (previewContext.textContent !== context) previewContext.textContent = context;
    if (previewSection.textContent !== label) previewSection.textContent = label;
    if (previewQuote.textContent !== quote) previewQuote.textContent = quote;
    previewHint.hidden = Boolean(editId);
    if (!editId && $('reader-bookmark-name').placeholder !== label) $('reader-bookmark-name').placeholder = label;
  }
  function resetForm() {
    editId = null; $('reader-bookmark-name').value = '';
    $('reader-bookmark-form').querySelector('[type="submit"]').textContent = 'Bookmark this place';
    $('reader-cancel-rename').hidden = true;
    updateBookmarkPreview();
  }
  const cancelRename = document.createElement('button'); cancelRename.type = 'button';
  cancelRename.id = 'reader-cancel-rename'; cancelRename.textContent = 'Cancel rename'; cancelRename.hidden = true;
  cancelRename.addEventListener('click',resetForm); $('reader-bookmark-form').append(cancelRename);
  function renderBookmarks() {
    const list = $('reader-bookmark-list'); list.replaceChildren();
    $('reader-bookmark-empty').hidden = model.bookmarks.length > 0;
    for (const mark of model.bookmarks) {
      const row = document.createElement('li'), visit = document.createElement('button');
      visit.type = 'button'; visit.className = 'reader-bookmark-go'; visit.textContent = mark.name;
      visit.addEventListener('click',() => { if (!wide.matches) closePanel(false,false); go(mark.place); });
      const quote = document.createElement('p'); quote.className = 'reader-bookmark-excerpt'; quote.textContent = mark.place.quote;
      quote.hidden = mark.place.quote === mark.place.label;
      const location = document.createElement('p'); location.className = 'reader-bookmark-location'; location.textContent = mark.place.label;
      location.hidden = mark.name === mark.place.label;
      const actions = document.createElement('div'); actions.className = 'reader-bookmark-actions';
      for (const action of ['Rename','Remove']) {
        const button = document.createElement('button'); button.type = 'button'; button.textContent = action;
        button.setAttribute('aria-label',action + ' bookmark: ' + mark.name);
        button.addEventListener('click',() => {
          if (action === 'Rename') {
            editId = mark.id; $('reader-bookmark-name').value = mark.name;
            $('reader-bookmark-form').querySelector('[type="submit"]').textContent = 'Save name';
            cancelRename.hidden = false; $('reader-bookmark-name').focus();
            updateBookmarkPreview();
          } else {
            const saved = updateState(data => { data.bookmarks = data.bookmarks.filter(item => item.id !== mark.id); });
            if (editId === mark.id) resetForm(); renderBookmarks();
            message(saved ? 'Bookmark removed.' : 'Removed for this visit; browser storage could not be updated.');
            $('reader-bookmark-name').focus();
          }
        }); actions.append(button);
      }
      row.append(visit,location,quote,actions); list.append(row);
    }
  }
  $('reader-bookmark-form').addEventListener('submit',event => {
    // Save exactly the place displayed above this button, including when the
    // mobile drawer covers the document or this form is renaming a saved place.
    event.preventDefault(); const place = previewPlace; if (!place) return;
    const name = (cleanText($('reader-bookmark-name').value) || place.label).slice(0,80);
    let limited = false;
    const saved = updateState(data => {
      if (editId) { const mark = data.bookmarks.find(item => item.id === editId); if (mark) mark.name = name; }
      else if (data.bookmarks.length >= 100) limited = true;
      else data.bookmarks.push({ id: crypto.randomUUID(),name,place });
    });
    if (limited) { message('This study has 100 bookmarks. Remove one before adding another.'); return; }
    const renamed = Boolean(editId);
    resetForm(); renderBookmarks(); message(saved ? (renamed ? 'Bookmark renamed.' : 'Bookmarked: ' + place.label) : 'Bookmark kept for this visit; browser storage is unavailable.');
  });
  $('reader-clear-data').addEventListener('click',() => { $('reader-clear-confirm').hidden = false; $('reader-clear-no').focus(); });
  $('reader-clear-no').addEventListener('click',() => { $('reader-clear-confirm').hidden = true; $('reader-clear-data').focus(); });
  $('reader-clear-yes').addEventListener('click',() => {
    clearTimeout(saveTimer); tracking = false; model = emptyState(); corrupt = false;
    const removed = write(documentKey,null); resetForm(); renderBookmarks();
    $('reader-resume').hidden = true; $('reader-clear-confirm').hidden = true;
    if (removed) $('reader-storage-hint').textContent = 'Reading position and bookmarks stay in this browser on this device.';
    message(removed ? 'Saved places cleared for this study.' : 'Cleared for this visit; browser storage could not be updated.');
    $('reader-clear-data').focus();
  });
  window.addEventListener('storage',event => {
    if (event.key === documentKey) {
      try {
        if (event.newValue && event.newValue.length > 200000) return;
        model = event.newValue ? state(JSON.parse(event.newValue)) : emptyState();
        corrupt = false; renderBookmarks();
        savedPosition = model.position;
        if (!savedPosition) $('reader-resume').hidden = true;
        else $('reader-resume-label').textContent = savedPosition.label || 'Your saved passage';
      } catch (_) { /* preserve this tab */ }
    }
  });

  function followHash() {
    let id; try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
    const item = passages.find(p => p.id === id) || headings.find(h => h.id === id);
    if (item) { startTracking(); go({ anchor:id,heading:item.heading,fraction:0,quote:'',label:item.text },{ focus:false,history:false }); }
  }
  window.addEventListener('hashchange',followHash);
  window.addEventListener('popstate',() => { if (location.hash) followHash(); });
  // Screen-only presentation. Original manuscript nodes retain their IDs and
  // text for saved anchors, search, print and PDF generation.
  function icon(node, name) {
    let template = document.querySelector(`template[data-reader-icon="${name}"]`);
    if (name === 'topic') { template = document.createElement('template'); template.innerHTML = JSON.parse($('reader-document-visual').textContent).icon; }
    if (!node || !template) return;
    const mark = template.content.cloneNode(true);
    node.prepend(mark); node.classList.add('reader-icon-label');
  }
  const stageInfo = studyStageInfo(location.pathname);
  const mins = readingMinutes(passages);
  const title = main.querySelector('h1');
  if (title) {
    const header = document.createElement('header'); header.className = 'reader-opening reader-chrome';
    const heading = document.createElement('h1'); heading.textContent = title.textContent;
    icon(heading,'topic'); header.append(heading); title.classList.add('reader-original-heading');
    const metadata = [...main.children].filter(node => node.matches('p') && /^(Author|Edited on):/.test(node.textContent.trim()));
    const line = document.createElement('p'); line.className = 'reader-byline';
    line.textContent = [JSON.parse($('reader-document-visual').textContent).status, ...metadata.map(node => node.textContent.trim().startsWith('Author:')
      ? (node.querySelector('a')?.textContent || node.textContent.replace(/^Author:\s*/, '').split('(')[0]).trim()
      : node.textContent.replace(/^Edited on:/,'Updated')), mins ? `~${mins} min read` : ''].filter(Boolean).join(' · ');
    const shortVersion = document.querySelector('#study-companions [data-short-version] a');
    if (shortVersion) {
      const link = document.createElement('a'); link.href = shortVersion.href; link.textContent = '5-minute version';
      line.append(line.textContent ? ' · ' : '', link);
    }
    const notes = document.querySelectorAll('#study-companions li:not([data-short-version])').length;
    if (notes) {
      const link = document.createElement('a'); link.href = '#study-companions';
      link.textContent = notes === 1 ? '1 companion note' : `${notes} companion notes`;
      // Looking at the list is not reading to the end: keep the place until the reader scrolls.
      link.addEventListener('click',() => { persistPosition(); clearTimeout(saveTimer); tracking = false; });
      line.append(line.textContent ? ' · ' : '', link);
    }
    if (line.textContent) header.append(line);
    if (stageInfo) {
      const pathBar = document.createElement('div'); pathBar.className = 'reader-path-context';
      const badge = document.createElement('a'); badge.className = 'reader-path-badge';
      badge.href = stageInfo.stageHref; badge.textContent = stageInfo.label;
      const summary = document.createElement('span'); summary.className = 'reader-path-summary';
      summary.textContent = `${stageInfo.question} — ${stageInfo.summary}`;
      pathBar.append(badge, summary);
      if (stageInfo.isCompanion) {
        const parentLink = document.createElement('a'); parentLink.className = 'reader-path-parent';
        parentLink.href = `${stageInfo.slug}.html`; parentLink.textContent = 'Main study →';
        pathBar.append(parentLink);
      }
      header.append(pathBar);
    }
    if (metadata.length) {
      const about = document.createElement('details'); about.className = 'reader-about';
      const summary = document.createElement('summary'); summary.textContent = 'About this study'; about.append(summary);
      for (const original of metadata) {
        original.classList.add('reader-original-metadata');
        const copy = original.cloneNode(true); copy.removeAttribute('class');
        for (const node of [copy,...copy.querySelectorAll('*')]) { node.removeAttribute('id'); node.removeAttribute('data-reader-passage'); }
        about.append(copy);
      }
      header.append(about);
    }
    main.before(header);
  }
  icon(back,'akhand-samaj');
  opener.textContent = 'Contents'; icon(opener,'menu');
  const find = document.createElement('button'); find.type = 'button'; find.id = 'reader-find';
  find.className = 'study-toolbar-control'; find.textContent = 'Find'; icon(find,'search');
  find.addEventListener('click',() => { selectTab('search'); openPanel(); $('reader-search-query').focus(); });
  opener.after(find);
  const readButton = document.createElement('button'); readButton.type = 'button'; readButton.id = 'reader-read';
  readButton.className = 'study-toolbar-control'; readButton.textContent = 'Read'; readButton.disabled = true;
  const stopButton = document.createElement('button'); stopButton.type = 'button'; stopButton.id = 'reader-read-stop';
  stopButton.className = 'study-toolbar-control'; stopButton.textContent = 'Stop'; stopButton.hidden = true;
  find.after(readButton,stopButton);
  for (const [name,mark] of Object.entries({contents:'menu',search:'search',notes:'notes',bookmarks:'bookmark',listen:'audio',display:'sun'})) icon($('reader-tab-' + name),mark);
  for (const [selector,mark] of [['.study-toolbar-discuss','discussion'],['.study-toolbar-download','download'],['.study-toolbar-feedback','notes']]) icon(toolbar.querySelector(selector),mark);
  toolbar.querySelector('.study-toolbar-download').lastChild.textContent = 'Download PDF';
  toolbar.querySelector('.study-toolbar-feedback').lastChild.textContent = 'Suggest a correction';
  const glossary = document.createElement('a'); glossary.className = 'study-toolbar-link';
  glossary.href = '/Studies/glossary.html'; glossary.textContent = 'Glossary';
  toolbar.querySelector('.study-toolbar-actions').append(glossary);
  const contents = $('reader-contents'), passage = $('reader-passage-tools');
  const help = document.createElement('details'); help.className = 'reader-help';
  const helpTitle = document.createElement('summary'); helpTitle.textContent = 'Passage links & sources'; help.append(helpTitle);
  help.append(passage.nextElementSibling,passage); contents.append(help);
  const footer = tools.querySelector('.reader-panel-footer');
  const saved = document.createElement('details'); saved.className = 'reader-help';
  const savedTitle = document.createElement('summary'); savedTitle.textContent = 'Saved reading places'; saved.append(savedTitle);
  saved.append(...footer.childNodes); $('reader-display').append(saved); footer.remove();
  for (const panelId of ['reader-search','reader-notes','reader-listen']) {
    const firstHelp = $(panelId).querySelector(':scope > p.reader-helper');
    if (firstHelp) {
      const box = document.createElement('details'); box.className = 'reader-help';
      const summary = document.createElement('summary'); summary.textContent = 'Help'; box.append(summary);
      firstHelp.before(box); box.append(firstHelp); $(panelId).append(box);
    }
  }
  $('selection-note').textContent = 'Add note'; $('selection-listen').textContent = 'Listen';
  $('selection-listen').title = 'Listen to selected text';
  icon($('selection-note'),'notes'); icon($('selection-listen'),'audio');
  icon($('reader-copy-passage'),'link'); icon($('reader-copy-citation'),'notes');
  const audioSettings = document.createElement('details'); audioSettings.className = 'reader-help';
  const audioTitle = document.createElement('summary'); audioTitle.textContent = 'Voice, speed & help'; audioSettings.append(audioTitle);
  const listen = $('reader-listen');
  let setting = listen.querySelector('label[for="listen-voice"]');
  while (setting) { const next = setting.nextElementSibling; audioSettings.append(setting); setting = next; }
  audioSettings.append($('listen-test')); listen.append(audioSettings);
  $('listen-pause').hidden = true; $('listen-resume').hidden = true;
  $('reader-bookmark-empty').textContent = 'Keep a place to return to. Your bookmarks will appear here.';
  icon($('reader-bookmark-empty'),'bookmark');
  const preview = document.createElement('p'); preview.className = 'reader-type-preview';
  preview.textContent = 'Understanding grows through careful study and observation.';
  $('reader-reset-display').before(preview);
  const stepper = document.createElement('div'); stepper.className = 'reader-text-stepper';
  const size = $('reader-font-size'); size.before(stepper);
  for (const delta of [-1,1]) {
    const button = document.createElement('button'); button.type = 'button'; button.textContent = delta < 0 ? 'A−' : 'A+';
    button.setAttribute('aria-label',delta < 0 ? 'Decrease text size' : 'Increase text size');
    button.addEventListener('click',() => { size.selectedIndex = Math.max(0,Math.min(size.options.length - 1,size.selectedIndex + delta)); size.dispatchEvent(new Event('change')); });
    stepper.append(button);
    if (delta < 0) stepper.append(size);
  }
  const focus = document.createElement('button'); focus.type = 'button'; focus.id = 'reader-focus';
  focus.textContent = 'Focus reading'; focus.setAttribute('aria-pressed','false');
  const exitFocus = document.createElement('button'); exitFocus.type = 'button'; exitFocus.id = 'reader-exit-focus';
  exitFocus.textContent = 'Exit focus'; exitFocus.hidden = true; exitFocus.className = 'study-toolbar-control'; toolbar.querySelector('.reader-toolbar-start').append(exitFocus);
  function setFocus(enabled) {
    root.toggleAttribute('data-reader-focus',enabled); focus.setAttribute('aria-pressed',String(enabled)); exitFocus.hidden = !enabled;
    if (enabled) { closePanel(false,false); more.open = false; exitFocus.focus(); }
    else { if (wide.matches && prefs.sidebar) openPanel(false); opener.focus(); }
    scheduleMeasure();
  }
  focus.addEventListener('click',() => setFocus(true)); exitFocus.addEventListener('click',() => setFocus(false));
  $('reader-display').prepend(focus);
  // A private note to the site's moderators, without signing in. Nothing outside
  // this site loads until a reader opens the form.
  function addUnclearPrompt(page) {
    const prompt = document.createElement('section'); prompt.id = 'reader-unclear'; prompt.className = 'reader-chrome';
    prompt.setAttribute('aria-labelledby','reader-unclear-title');
    prompt.innerHTML = `<h2 id="reader-unclear-title">Was anything unclear?</h2>
      <p>Tell us which passage was hard to follow, so that we can explain it better. You do not need to sign in.</p>
      <button type="button">Tell us what was unclear</button>`;
    const dialog = document.createElement('dialog'); dialog.id = 'reader-unclear-dialog'; dialog.className = 'reader-chrome';
    dialog.setAttribute('aria-labelledby','reader-unclear-heading');
    dialog.innerHTML = `<header class="reader-panel-header"><h2 id="reader-unclear-heading">What was unclear?</h2><button type="button" class="reader-unclear-close" aria-label="Close">×</button></header>
      <form>
        <label for="reader-unclear-part">Which part?</label><select id="reader-unclear-part"></select>
        <label for="reader-unclear-note">What was hard to follow?</label><textarea id="reader-unclear-note" rows="4" maxlength="1000" required aria-describedby="reader-unclear-private"></textarea>
        <p id="reader-unclear-private">Only the site’s moderators can read this, and we delete it within a year. We do not save who sent it, so we cannot reply. Please leave out your name and contact details. For an answer, use <a class="study-toolbar-discuss">Discuss</a>.</p>
        <div id="reader-unclear-check"></div>
        <p id="reader-unclear-status" role="status"></p>
        <button type="submit">Send</button>
      </form>
      <div id="reader-unclear-done" hidden><p tabindex="-1"></p><button type="button">Tell us about another passage</button><button type="button" class="reader-unclear-close">Close</button></div>`;
    main.after(prompt); document.body.append(dialog);
    const form = dialog.querySelector('form'), done = $('reader-unclear-done'), thanks = done.querySelector('p');
    const part = $('reader-unclear-part'), note = $('reader-unclear-note'), status = $('reader-unclear-status');
    const send = form.querySelector('[type="submit"]');
    form.querySelector('a').href = toolbar.querySelector('.study-toolbar-discuss').href;
    const parts = headings.filter(item => /^H[23]$/.test(item.node.tagName));
    part.append(new Option('The page as a whole',''),
      ...parts.map(item => new Option((item.node.tagName === 'H3' ? '\u2003' : '') + item.text,item.id)));
    function show(place) {
      // Unsent text keeps the part it was written about.
      if (!note.value.trim()) {
        const at = headings.findIndex(item => item.id === (place?.subheading || place?.heading));
        part.value = headings.slice(0,at + 1).reverse().find(item => parts.includes(item))?.id || '';
      }
      form.hidden = false; done.hidden = true; status.textContent = '';
      if (!dialog.open) dialog.showModal();
      note.focus(); prepareCheck().catch(() => {}); // Sending tries again and reports it.
    }

    // Cloudflare's check for automated messages, the one used for email sign-in.
    let loading = null, widget = null, token = '', settle = null;
    function finishCheck(value) { token = value; settle?.(value); settle = null; }
    function prepareCheck() {
      loading ||= new Promise((resolve,reject) => {
        if (window.turnstile) { resolve(); return; }
        const script = document.createElement('script'); script.async = true;
        script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
        script.onload = () => window.turnstile ? resolve() : reject(new Error('check'));
        script.onerror = () => { script.remove(); reject(new Error('check')); };
        document.head.append(script);
      }).then(() => {
        const box = $('reader-unclear-check');
        widget = window.turnstile.render(box,{
          sitekey: '0x4AAAAAADoBfrNV5lPeJQWO', action: 'turnstile-spin-v1', appearance: 'interaction-only',
          theme: getComputedStyle(root).colorScheme.includes('dark') ? 'dark' : 'light',
          size: box.clientWidth < 300 ? 'compact' : 'flexible', callback: finishCheck,
          'expired-callback': () => { token = ''; }, 'error-callback': () => { finishCheck(''); return true; },
        });
      }).catch(error => { loading = null; throw error; });
      return loading;
    }
    async function passCheck() {
      await prepareCheck();
      if (token) return token;
      status.textContent = 'Checking that this is not an automated message…';
      let timer;
      const value = await new Promise(resolve => { settle = resolve; timer = setTimeout(() => finishCheck(''),60000); });
      clearTimeout(timer);
      if (!value) throw new Error('check');
      return value;
    }
    form.addEventListener('submit',async event => {
      event.preventDefault();
      if (send.disabled) return;
      if (!note.value.trim()) { status.textContent = 'Say in a line or two what was hard to follow.'; note.focus(); return; }
      const about = part.value ? cleanText(part.selectedOptions[0].textContent) : '';
      send.disabled = true; status.textContent = 'Sending…';
      let problem = 'Your note was not sent.';
      try {
        let turnstileToken;
        try { turnstileToken = await passCheck(); }
        catch (error) { problem = 'The check for automated messages did not finish.'; throw error; }
        status.textContent = 'Sending…';
        const response = await fetch('/api/discussions/unclear',{ method: 'POST',credentials: 'omit',headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ page,headingId: part.value.slice(0,200),heading: about.slice(0,200),note: note.value.trim(),turnstileToken }) });
        if (response.status === 429) problem = 'We cannot take more notes at the moment.';
        if (!response.ok) throw new Error('refused');
        thanks.textContent = about ? `Thank you. We have your note about “${about}”.` : 'Thank you. We have your note.';
        note.value = ''; status.textContent = ''; form.hidden = true; done.hidden = false;
        if (dialog.open) thanks.focus(); else message(thanks.textContent);
      } catch (_) {
        status.textContent = (navigator.onLine === false ? 'You are offline.' : problem) + ' Your text is still here; please try again' + (problem.startsWith('We cannot') ? ' later.' : '.');
      } finally {
        send.disabled = false; token = ''; // Each check serves one note.
        if (widget !== null) window.turnstile.reset(widget);
      }
    });
    for (const button of dialog.querySelectorAll('.reader-unclear-close')) button.addEventListener('click',() => dialog.close());
    done.querySelector('button').addEventListener('click',() => show(null));
    prompt.querySelector('button').addEventListener('click',() => show(null));
    const here = document.createElement('button'); here.type = 'button'; here.className = 'study-toolbar-link'; here.id = 'reader-unclear-here';
    here.textContent = 'Something unclear?';
    here.addEventListener('click',() => {
      const place = currentPlace();
      more.open = false; more.querySelector('summary').focus({ preventScroll: true }); // Closing the form returns here.
      show(place);
    });
    feedback.before(here);
    return prompt;
  }
  const notePage = unclearPage(location.pathname);
  const unclear = notePage ? addUnclearPrompt(notePage) : null;
  const ending = document.createElement('nav'); ending.className = 'reader-ending reader-chrome'; ending.setAttribute('aria-label','Continue after this study');
  for (const node of [back,toolbar.querySelector('.study-toolbar-discuss')]) { const link = node.cloneNode(true); link.removeAttribute('id'); ending.append(link); }
  if (origin.get('from') === 'start-here' && /^[1-4]$/.test(origin.get('stage') || '')) {
    const next = document.createElement('a'), destination = new URL(back.href);
    const stage = Number(origin.get('stage')) + 1; destination.searchParams.set('stage',stage); destination.hash = 'path-stage-' + stage;
    next.href = destination.href; next.textContent = `Continue to stage ${stage} →`; ending.append(next);
  } else if (stageInfo) {
    const stageLink = document.createElement('a');
    stageLink.href = stageInfo.stageHref;
    stageLink.textContent = stageInfo.stage > 0 ? `Stage ${stageInfo.stage} · ${stageInfo.domain} in Start here` : 'View in Start here';
    ending.append(stageLink);
    if (stageInfo.stage >= 1 && stageInfo.stage <= 4) {
      const next = document.createElement('a');
      next.href = stageInfo.nextHref;
      next.textContent = `Continue to stage ${stageInfo.nextStage} · ${stageInfo.nextDomain} →`;
      ending.append(next);
    }
  }
  ($('study-companions') || unclear || main).after(ending);
  renderBookmarks(); opener.hidden = false;
  const fallback = $('study-contents'); if (fallback) fallback.hidden = true;
  measure();
  if (wide.matches && prefs.sidebar) openPanel(false);
  let savedPosition = model.position;
  tracking = !savedPosition || Boolean(location.hash);
  // "Continue reading" on the studies page has already asked, so go straight there.
  const resume = Boolean(savedPosition) && !location.hash && origin.has('resume');
  if (savedPosition && !location.hash && !resume) {
    $('reader-resume-label').textContent = savedPosition.label || 'Your saved passage';
    $('reader-resume').hidden = false;
  }
  $('reader-resume-go').addEventListener('click',() => go(savedPosition));
  $('reader-resume-dismiss').addEventListener('click',() => { startTracking(); measure(); persistPosition(); });
  window.AMDReaderFeatures?.({ main,passages,headings,tools,wide,capture,go,measure,scheduleMeasure,
    closePanel,openPanel,selectTab,message,cleanText });
  for (const button of main.querySelectorAll('.reader-enlarge')) icon(button,'expand');
  window.AMDStudyTools?.({ main,passages,headings,tools,wide,capture,go,scheduleMeasure,
    currentPlace,onPlaceChange:listener => placeListeners.add(listener),closePanel,openPanel,selectTab,message,cleanText });
  requestAnimationFrame(() => {
    measure();
    if (location.hash) followHash();
    else if (resume) { startTracking(); go(savedPosition,{ history: false }); }
  });
})();
