import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';

import { findBrokenLinks } from '../tools/check_links.mjs';

test('findBrokenLinks reports internal links that do not resolve in the built site', () => {
  const dir = mkdtempSync(join(tmpdir(), 'tvb-check-links-'));
  try {
    for (const page of ['glossary', 'bb-monitors', 'tvb-simulator-monitors']) {
      mkdirSync(join(dir, page), { recursive: true });
      writeFileSync(join(dir, page, 'index.html'), '<html><body></body></html>');
    }
    mkdirSync(join(dir, 'notebooks'), { recursive: true });
    writeFileSync(join(dir, 'notebooks', 'intro.ipynb'), '{}');
    const links = [
      '/tvb-docs/glossary',
      '/tvb-docs/tvb-simulator-monitors/#cls-eeg',
      '/tvb-docs/notebooks/intro.ipynb',
      '/tvb-docs/lite/lab/index.html?path=intro.ipynb',
      'https://example.org/missing',
      '#section',
      '../glossary/',
      'tvb-simulator-monitors/#cls-eeg',
      '/tvb-docs/bb-integration/',
      '/tvb-docs/sweep/bifurcation.md',
      '/glossary',
    ];
    writeFileSync(
      join(dir, 'bb-monitors', 'index.html'),
      `<html><body>${links.map((href) => `<a class="link" href="${href}">x</a>`).join('')}</body></html>`,
    );

    const { broken, checked } = findBrokenLinks({ htmlDir: dir, baseUrl: '/tvb-docs' });
    assert.deepEqual(broken.map(({ href }) => href), [
      'tvb-simulator-monitors/#cls-eeg',
      '/tvb-docs/bb-integration/',
      '/tvb-docs/sweep/bifurcation.md',
      '/glossary',
    ]);
    assert.ok(broken.every(({ page }) => page === 'bb-monitors/index.html'));
    assert.equal(checked, 7);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
