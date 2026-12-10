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


if __name__ == "__main__":
    unittest.main()
