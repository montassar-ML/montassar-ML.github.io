---
layout: page
permalink: /publications/
title: publications
description: Peer-reviewed articles, manuscripts under review, and preprints. Click "bib" for a citation.
nav: true
nav_order: 2
---

<!-- _pages/publications.md -->

{% include bib_search.liquid %}

<div class="publications">

<h2 class="bibliography">Peer-reviewed articles</h2>
{% bibliography --group_by none --query @article %}

<h2 class="bibliography">Under review or submitted</h2>
{% bibliography --group_by none --query @unpublished %}

<h2 class="bibliography">Preprints</h2>
{% bibliography --group_by none --query @misc %}

</div>

## Conferences

- **ACS Spring 2026**, Atlanta, USA, March 2026: abstract accepted.
- **RSC AI in Chemistry Symposium**, Cambridge, UK, September 2025.
- **AI4X**, National University of Singapore, July 2025.
- **RSC / E-MRS Bridging Global Science in Qatar**, 2025.
