---
layout: page
title: Trustworthy machine learning for perovskite oxides
description: Leakage-free models for 4,914 ABO₃ compositions, with conformal uncertainty and DFT re-checks.
img: assets/img/research/perovskite.png
importance: 4
category: earlier projects
---

**KFUPM, MSc research.** Composition-based machine-learning models for the formation energy, electronic gap and oxygen-vacancy formation energy of 4,914 ABO<sub>3</sub> perovskite compositions.

The focus was on knowing when a prediction can be trusted:

- **Chemistry-holdout splits**, so the test set contains elements the model has never seen, instead of random splits that leak information.
- **Applicability-domain analysis** to flag compositions far from the training data.
- **Conformal prediction intervals** that give each prediction a calibrated uncertainty.
- **DFT re-checks** with VASP of 12 prioritised candidates, to test whether the model's ranking holds up.

{% bibliography --group_by none --query @*[key=bouzidi2026perovskite] %}
