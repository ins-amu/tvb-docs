import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';

import { isLiteHref, markLiteLinks } from '../content/_static/lite-links.mjs';
import { stageLiteLinks } from '../tools/stage_lite_links.mjs';

test('isLiteHref matches root-relative and BASE_URL /lite/ links only', () => {
  assert.equal(isLiteHref('/lite/lab/index.html', 'http://localhost:8000/quickstart-guide/'), true);
  assert.equal(
    isLiteHref('/tvb-docs/lite/lab/index.html?path=getting-started/quickstart-guide.ipynb', 'https://ins-amu.github.io/tvb-docs/quickstart-guide/'),
    true,
  );
  assert.equal(isLiteHref('/what-is-tvb', 'http://localhost:8000/'), false);
  assert.equal(isLiteHref('/notebooks/tutorials/first-simulation.ipynb', 'http://localhost:8000/'), false);
  assert.equal(isLiteHref('https://example.org/lite/lab/index.html', 'http://localhost:8000/'), false);
});

test('markLiteLinks sets target=_blank and rel=noopener noreferrer on /lite/ anchors', () => {
  const makeAnchor = (href, rel = null) => {
    const attrs = new Map([['href', href]]);
    if (rel) attrs.set('rel', rel);
    return {
      getAttribute: (k) => attrs.get(k) ?? null,
      setAttribute: (k, v) => attrs.set(k, v),
      attrs,
    };
  };

  const aLite = makeAnchor('/tvb-docs/lite/lab/index.html?path=getting-started/quickstart-guide.ipynb');
  const aDoc = makeAnchor('/tvb-docs/what-is-tvb');
  const fakeDoc = { querySelectorAll: () => [aLite, aDoc] };

  const count = markLiteLinks(fakeDoc, 'https://ins-amu.github.io/tvb-docs/');
  assert.equal(count, 1);
  assert.equal(aLite.getAttribute('target'), '_blank');
  assert.equal(aLite.getAttribute('rel'), 'noopener noreferrer');
  assert.equal(aDoc.getAttribute('target'), null);
});

test('stageLiteLinks copies helper and injects relative script tag idempotently', () => {
  const dir = mkdtempSync(join(tmpdir(), 'tvb-lite-links-'));
  try {
    mkdirSync(join(dir, 'quickstart-guide'), { recursive: true });
    mkdirSync(join(dir, 'lite', 'lab'), { recursive: true });
    writeFileSync(join(dir, 'index.html'), '<html><body>hi</body></html>');
    writeFileSync(join(dir, 'quickstart-guide', 'index.html'), '<html><body>qs</body></html>');
    writeFileSync(join(dir, 'lite', 'lab', 'index.html'), '<html><body>lite</body></html>');

    const first = stageLiteLinks({ htmlDir: dir });
    assert.equal(first.injected, 2);
    assert.match(readFileSync(join(dir, 'index.html'), 'utf8'), /src="lite-links\.mjs"/);
    assert.match(readFileSync(join(dir, 'quickstart-guide', 'index.html'), 'utf8'), /src="\.\.\/lite-links\.mjs"/);
    assert.doesNotMatch(readFileSync(join(dir, 'lite', 'lab', 'index.html'), 'utf8'), /lite-links\.mjs/);

    const second = stageLiteLinks({ htmlDir: dir });
    assert.equal(second.injected, 0);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
