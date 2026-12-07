/**
 * Open same-origin JupyterLite links (`/lite/...`, including under `BASE_URL`
 * subpaths such as `/tvb-docs/lite/...`) in a new browser tab without
 * hardcoding production URLs in Markdown or `myst.yml`.
 */

const LITE_PATH_RE = /(?:^|\/)lite(?:\/|$)/;

/**
 * Return true when `href` resolves to a same-origin `/lite` path.
 */
export function isLiteHref(href, baseUrl = 'http://localhost/') {
  if (!href || typeof href !== 'string') return false;
  try {
    const base = new URL(baseUrl);
    const resolved = new URL(href, base);
    if (resolved.origin !== base.origin) return false;
    return LITE_PATH_RE.test(resolved.pathname);
  } catch {
    return false;
  }
}

/**
 * Ensure matching same-origin `/lite` anchors open in a new tab safely.
 */
export function markLiteLinks(doc, baseUrl = 'http://localhost/') {
  if (!doc || typeof doc.querySelectorAll !== 'function') return 0;
  let updated = 0;
  for (const anchor of doc.querySelectorAll('a[href]')) {
    const href = anchor.getAttribute('href');
    if (!isLiteHref(href, baseUrl)) continue;
    if (anchor.getAttribute('target') !== '_blank') {
      anchor.setAttribute('target', '_blank');
      updated++;
    }
    const relTokens = new Set(
      (anchor.getAttribute('rel') || '').split(/\s+/).filter(Boolean),
    );
    relTokens.add('noopener');
    relTokens.add('noreferrer');
    anchor.setAttribute('rel', [...relTokens].join(' '));
  }
  return updated;
}

if (typeof document !== 'undefined' && typeof window !== 'undefined') {
  const apply = () => markLiteLinks(document, window.location.href);
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', apply, { once: true });
  } else {
    apply();
  }
  if (typeof MutationObserver !== 'undefined' && document.documentElement) {
    const observer = new MutationObserver(apply);
    observer.observe(document.documentElement, { childList: true, subtree: true });
  }
}
