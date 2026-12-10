---
bibliography:
  - content/references.bib
---
# The Virtual Brain documentation

The Virtual Brain (TVB) is an open-source ecosystem for simulating whole-brain
dynamics. It combines a structural connectome (a map of the connections
between brain regions, either averaged across a group or based on an
individual's own brain scans) with neural mass models describing the activity
of each region. The resulting simulated brain activity can be compared with
real recordings such as EEG, MEG or fMRI (@sanzleon2013, @schirner2022).

**New to TVB?** Read [What is TVB?](content/getting-started/what-is-tvb.md),
then follow [Installation](content/getting-started/installation.md) instructions and the
[Quickstart guide](content/getting-started/quickstart-guide.ipynb).

## Navigating the documentation

| Section | Contents | Start with |
| --- | --- | --- |
| **Getting started** | What TVB is, how to install it, and a first simulation | [What is TVB?](content/getting-started/what-is-tvb.md) |
| **User guide** | How to build, run and analyse simulations: building blocks, preparing data, understanding output, parameter sweeps, inference, high-performance computing, high-resolution and Mosaic simulations | [Mathematical framework](content/user-guide/mathematical-framework.md) |
| **Model zoo** | Detailed explanations of the neural mass models available in TVB, and instructions how to add your own | [Introduction](content/model-zoo/intro.md) |
| **Tutorials and applications** | Live interactive tutorials, worked scripting notebooks, step-by-step Web GUI walkthroughs, structural lesion studies, and EduCase video lectures | [Tutorials](content/tutorials/tut-index.md) |
| **Reference** | Python API reference for `tvb-library` and Web Interface Reference (`tvb-framework`) with archival workshop handouts | [API reference](content/reference/api/index.md) · [Web GUI reference](content/reference/gui/gui-ref-overview.md) |

Look up unfamiliar terms in the [Glossary](content/glossary.md). If you have an issue or want to contribute to these docs, go to [Community & contributing](content/about/about-this-site.md).

The code examples in these docs are run every time the site is built, so they
stay working as TVB changes.

% REVIEW: decide whether JupyterLite stays part of the site and where to feature it. These links only work in the full (CI) build, not in a local preview.
:::{tip} Try TVB in your browser
You can run simulations here without installing anything:
[open JupyterLite Lab](/lite/lab/index.html), or go straight to
[your first simulation](/lite/lab/index.html?path=tutorials/first-simulation.ipynb).
:::
