// Stage the JupyterLite new-tab link helper into _build/html/
// and inject the relative-URL module script into built documentation HTML pages.
import { copyFileSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT_ID = 'tvb-lite-links-script';

/**
 * Copy `lite-links.mjs` into `htmlDir` and inject `<script id="tvb-lite-links-script" ...>`
 * into documentation HTML files (excluding `_build/html/lite/` and `_build/html/notebooks/`).
 */
export function stageLiteLinks({
  htmlDir = '_build/html',
  scriptSrc = 'content/_static/lite-links.mjs',
} = {}) {
  mkdirSync(htmlDir, { recursive: true });
  const target = join(htmlDir, 'lite-links.mjs');
  copyFileSync(scriptSrc, target);

  let injected = 0;
  for (const name of readdirSync(htmlDir, { recursive: true })) {
    const normalized = String(name).replaceAll('\\', '/');
    if (!normalized.endsWith('.html')) continue;
    const parts = normalized.split('/');
    if (parts.some((part) => part.startsWith('_'))) continue;
    if (parts[0] === 'lite' || parts[0] === 'notebooks') continue;
    if (parts[parts.length - 1] === 'phase-plane-standalone.html') continue;

    const path = join(htmlDir, name);
    const document = readFileSync(path, 'utf8');
    if (!document.includes('</body>') || document.includes(`id="${SCRIPT_ID}"`)) continue;
    const src = relative(dirname(path), target).replaceAll('\\', '/');
    const tag = `<script id="${SCRIPT_ID}" type="module" src="${src}"></script>`;
    writeFileSync(path, document.replace('</body>', `${tag}</body>`));
    injected++;
  }
  return { injected, target };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const { injected } = stageLiteLinks();
  console.log(`Staged JupyterLite new-tab link helper on ${injected} HTML pages.`);
}
