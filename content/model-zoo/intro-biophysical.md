---
title: Biophysical Models
bibliography:
  - ../references.bib
---

# Biophysical Models

The biophysically inspired neural mass models describe the neuronal population with the help of mesoscopic state variables with direct relation to the underlying biology on the microscopic scale (e.g. mean firing rate or membrane potential).

The first approach to creating such mesoscopic description is through formalization of the hypotheses about microscopic biological mechanisms. Mean-field theory is here applied to networks of coupled neurons (using the tools of statistical physics), in order to derive an explicit link between the microscopic and mesoscopic levels of description. These models differ in the properties of the underlying spiking population, and the assumptions and approach to the mean field derivation (@brunel2001, @stefanescu2008, @zerlaut2018 | [⚙️](cards/adex-mean-field.md)). Notable class of models referred to as next-generation neural mass models provide exact time-dependent derivation of the mesoscopic equations ( @montbrio2015 | [⚙️](cards/montbrio-pazo-roxin.md), @coombesByrne2019, @dumontGutkin2019).

Second approach operationalizes directly the hypotheses about the mesoscopic biological mechanisms. Here, the populations' activity expressed in firing rates and post-synaptic potentials interact through sigmoid functions (@wilsonCowan1972, @jansenRit1995, @liley2001, @wendling2002).
