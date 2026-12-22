"""Tests for tools.stage_lite content exclusions and notebook staging."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools import stage_lite


def _write_minimal_ipynb(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    nb = {
        "cells": [
            {
                "cell_type": "code",
                "metadata": {"tags": ["skip-execution"]},
                "source": ["1 + 1\n"],
                "outputs": [],
                "execution_count": None,
            }
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    path.write_text(json.dumps(nb), encoding="utf-8")


MYST_PAGE = """---
kernelspec:
  name: python3
  display_name: Python 3
  language: python
---

# Page

:::{tip} Open in Lab
Run it in the [Lab](/lite/lab/index.html).
:::

Recorded by {term}`monitors <Monitor>` with a {term}`Connectivity`.

```python
text = ":::{tip} stays"  # {term}`stays`
```

```{code-cell} ipython3
label = ":::{note} code is not touched {term}`x`"
print(label)
```
"""

CODE_CELL = 'label = ":::{note} code is not touched {term}`x`"\nprint(label)'


def _markdown_and_code(ipynb_path: Path) -> tuple[str, list[str]]:
    nb = json.loads(ipynb_path.read_text(encoding="utf-8"))
    markdown = "".join(
        "".join(cell["source"]) for cell in nb["cells"] if cell["cell_type"] == "markdown"
    )
    code = ["".join(cell["source"]).strip() for cell in nb["cells"] if cell["cell_type"] == "code"]
    return markdown, code


class StageLiteTests(unittest.TestCase):
    def test_gui_and_reference_gui_are_excluded(self) -> None:
        self.assertTrue(stage_lite.is_excluded_content(("gui", "gui-getting-started.md")))
        self.assertTrue(stage_lite.is_excluded_content(("gui", "figures", "shot.webp")))
        self.assertTrue(stage_lite.is_excluded_content(("reference", "gui", "gui-ref-overview.md")))
        self.assertTrue(stage_lite.is_excluded_content(("reference", "gui", "figures", "shot.webp")))
        self.assertTrue(stage_lite.is_excluded_content(("reference", "api", "index.md")))
        self.assertFalse(stage_lite.is_excluded_content(("tutorials", "epilepsy-modeling.ipynb")))
        self.assertFalse(stage_lite.is_excluded_content(("reference", "model-cards", "linear.md")))

    def test_stage_notebooks_only_syncs_raw_tutorial_ipynb_and_excludes_gui_and_demos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            content_dir = root / "content"
            download_dir = root / "notebooks"

            _write_minimal_ipynb(content_dir / "tutorials" / "epilepsy-modeling.ipynb")
            _write_minimal_ipynb(content_dir / "demos" / "demo_only.ipynb")
            _write_minimal_ipynb(content_dir / "gui" / "ignored.ipynb")

            exec_md = content_dir / "tutorials" / "live.md"
            exec_md.parent.mkdir(parents=True, exist_ok=True)
            exec_md.write_text("# Live\n\n```{code-cell} ipython3\nprint('hi')\n```\n", encoding="utf-8")

            stage_lite.stage_notebooks_only(content_dir, download_dir)

            self.assertTrue((download_dir / "tutorials" / "epilepsy-modeling.ipynb").is_file())
            self.assertTrue((download_dir / "tutorials" / "live.ipynb").is_file())
            self.assertFalse((download_dir / "demos" / "demo_only.ipynb").exists())
            self.assertFalse((download_dir / "gui" / "ignored.ipynb").exists())

    def test_stage_lite_keeps_static_notebooks_in_lite_and_downloads_while_excluding_gui(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            content_dir = root / "content"
            lite_dir = root / "lite_contents"
            download_dir = root / "notebooks"

            _write_minimal_ipynb(content_dir / "tutorials" / "resting-state-networks.ipynb")
            _write_minimal_ipynb(content_dir / "demos" / "demo_only.ipynb")

            gui_fig = content_dir / "gui" / "figures" / "shot.webp"
            gui_fig.parent.mkdir(parents=True, exist_ok=True)
            gui_fig.write_bytes(b"RIFF....WEBP")

            ref_gui_fig = content_dir / "reference" / "gui" / "figures" / "viz.webp"
            ref_gui_fig.parent.mkdir(parents=True, exist_ok=True)
            ref_gui_fig.write_bytes(b"RIFF....WEBP")

            stage_lite.stage_lite(root, content_dir, lite_dir, download_dir)

            # Static tutorial notebooks stay available in BOTH JupyterLite and /notebooks/ downloads
            self.assertTrue((lite_dir / "tutorials" / "resting-state-networks.ipynb").is_file())
            self.assertTrue((download_dir / "tutorials" / "resting-state-networks.ipynb").is_file())
            # Demos stay in JupyterLite but are not mirrored to /notebooks/
            self.assertTrue((lite_dir / "demos" / "demo_only.ipynb").is_file())
            self.assertFalse((download_dir / "demos" / "demo_only.ipynb").exists())
            # GUI & Web UI Reference screenshots are completely excluded from Lite
            self.assertFalse((lite_dir / "gui").exists())
            self.assertFalse((lite_dir / "reference" / "gui").exists())


    def test_myst_markdown_to_notebook_rewrites_admonitions_and_roles(self) -> None:
        text = (
            ":::{note}\n:class: dropdown\nPlain note.\n\nSecond line.\n:::\n"
            "```{warning} Careful\nBody\n```\n"
            "See {term}`Monitor`, {term}`monitors <Monitor>`, {attr}`~tvb.simulator.Simulator.dt`"
            " and {math}`x^2`.\n"
        )
        self.assertEqual(
            stage_lite.myst_markdown_to_notebook(text),
            "> **Note**\n>\n> Plain note.\n>\n> Second line.\n"
            "> **Warning: Careful**\n>\n> Body\n"
            "See Monitor, monitors, `dt` and $x^2$.\n",
        )

    def test_myst_markdown_to_notebook_keeps_code_blocks_and_unknown_directives(self) -> None:
        text = (
            "```python\n:::{tip} not an admonition\n{term}`x`\n:::\n```\n"
            ":::{iframe} https://example.org\n:width: 100%\n:::\n"
            ":::{tip} never closed\n"
        )
        self.assertEqual(stage_lite.myst_markdown_to_notebook(text), text)

    def _check_converted_page(self, convert) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "page.md"
            md_path.write_text(MYST_PAGE, encoding="utf-8")
            ipynb_path = Path(tmp) / "page.ipynb"
            convert(md_path, ipynb_path)
            markdown, code = _markdown_and_code(ipynb_path)

        self.assertNotIn(":::{tip} Open in Lab", markdown)
        self.assertNotIn("{term}`monitors", markdown)
        self.assertIn("> **Tip: Open in Lab**", markdown)
        self.assertIn("> Run it in the [Lab](/lite/lab/index.html).", markdown)
        self.assertIn("Recorded by monitors with a Connectivity.", markdown)
        self.assertIn('```python\ntext = ":::{tip} stays"  # {term}`stays`\n```', markdown)
        self.assertEqual(code, [CODE_CELL])

    def test_fallback_converter_rewrites_myst_markdown(self) -> None:
        self._check_converted_page(stage_lite.convert_with_fallback)

    @unittest.skipIf(stage_lite._get_jupytext() is None, "jupytext is not installed")
    def test_jupytext_converter_rewrites_myst_markdown(self) -> None:
        jupytext_mod = stage_lite._get_jupytext()
        self._check_converted_page(
            lambda md, nb: stage_lite.convert_with_jupytext(md, nb, jupytext_mod)
        )


if __name__ == "__main__":
    unittest.main()
