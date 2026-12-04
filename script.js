(() => {
  const key = 'fleetiq-language';
  const supported = new Set(['ro','en','de','fr','it','es']);
  document.querySelectorAll('a[data-lang]').forEach(link => {
    link.addEventListener('click', () => {
      try { localStorage.setItem(key, link.dataset.lang); } catch {}
    });
  });
  const root = document.documentElement.dataset.entry;
  if (root) {
    try {
      const language = localStorage.getItem(key);
      if (supported.has(language) && language !== document.documentElement.lang) {
        const target = document.querySelector('link[hreflang="' + language + '"]');
        if (target) {
          const selected = new URL(target.href);
          const base = document.querySelector('meta[name="project-base"]').content;
          const relative = selected.pathname.slice(base.length);
          location.replace(base + relative + location.search + location.hash);
        }
      }
    } catch {}
  }
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const container = event.target.closest('details[open]') || document.querySelector('.site-head details[open]');
    if (container) { container.open = false; container.querySelector('summary').focus(); }
  });
  document.addEventListener('click', event => {
    document.querySelectorAll('.site-head details[open]').forEach(menu => {
      if (!menu.contains(event.target)) menu.open = false;
    });
  });
})();
