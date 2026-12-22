// Check that internal links in the built HTML point to pages or files that exist.
// JupyterLite is built in a separate CI job, so links into /lite/ are not checked here.
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { join, posix, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const EXTERNAL = /^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i;

export function findBrokenLinks({ htmlDir = '_build/html', baseUrl = process.env.BASE_URL ?? '' } = {}) {
  const base = baseUrl.replace(/\/$/, '');
  const exists = (path) => {
    const file = join(htmlDir, decodeURIComponent(path));
    if (existsSync(join(file, 'index.html'))) return true;
    return existsSync(file) && statSync(file).isFile();
  };

  const broken = [];
  let checked = 0;
  for (const name of readdirSync(htmlDir, { recursive: true })) {
    const page = String(name).replaceAll('\\', '/');
    if (!page.endsWith('.html') || page.startsWith('lite/')) continue;
    const html = readFileSync(join(htmlDir, name), 'utf8');
    for (const [, href] of html.matchAll(/<a\s[^>]*?href="([^"]*)"/g)) {
      if (EXTERNAL.test(href)) continue;
      let path = href.replaceAll('&amp;', '&').split(/[?#]/)[0];
      if (!path) continue;
      if (path.startsWith('/')) {
        if (base && path !== base && !path.startsWith(`${base}/`)) {
          broken.push({ page, href });
          continue;
        }
        path = path.slice(base.length) || '/';
      } else {
        path = posix.join('/', posix.dirname(page), path);
      }
      if (path === '/lite' || path.startsWith('/lite/')) continue;
      checked++;
      if (!exists(path)) broken.push({ page, href });
    }
  }
  return { broken, checked };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const { broken, checked } = findBrokenLinks();
  for (const { page, href } of broken) console.error(`${page}: broken link to "${href}"`);
  console.log(`Checked ${checked} internal links. Found ${broken.length} broken.`);
  if (broken.length) process.exit(1);
}
