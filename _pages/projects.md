---
layout: page
title: Research
permalink: /research/
description: Current work at Qatar University and earlier projects. Each card opens a short summary with its papers.
nav: true
nav_order: 1
display_categories: [Current work, Earlier projects]
horizontal: false
---

<!-- pages/projects.md -->

<div class="scales">
  <figure>
    {% include figure.liquid loading="eager" path="assets/img/research/sac-cn.png" alt="Ball-and-stick render of a nickel atom anchored in the six-fold nitrogen pore of heptazine carbon nitride, with a hydrogen atom above it" class="img-fluid" %}
    <figcaption><strong>Atoms</strong><br>Single- and dual-atom sites, periodic DFT</figcaption>
  </figure>
  <figure>
    {% include figure.liquid loading="eager" path="assets/img/research/il-mof.png" alt="MIL-68(In) framework viewed down its channels, with [BMIM][BF4] ion pairs inside the hexagonal pores" class="img-fluid" %}
    <figcaption><strong>Frameworks</strong><br>Ionic liquids in MOFs, COSMO-RS and DFT</figcaption>
  </figure>
  <figure>
    {% include figure.liquid loading="eager" path="assets/img/research/perovskite.png" alt="Cubic SrTiO3 perovskite unit cell with titanium at the centre, oxygen on the faces and one oxygen vacancy shown as a translucent sphere" class="img-fluid" %}
    <figcaption><strong>Data</strong><br>Machine learning with calibrated uncertainty</figcaption>
  </figure>
</div>
<div class="caption">Three scales of one question: which material makes hydrogen most efficiently, and how sure can we be? All structures are rendered from atomic coordinates.</div>

<div class="projects">
{% if site.enable_project_categories and page.display_categories %}
  <!-- Display categorized projects -->
  {% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}">
    <h2 class="category">{{ category }}</h2>
  </a>
  {% assign categorized_projects = site.projects | where: "category", category %}
  {% assign sorted_projects = categorized_projects | sort: "importance" %}
  <!-- Generate cards for each project -->
  {% if page.horizontal %}
  <div class="container">
    <div class="row row-cols-1 row-cols-md-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="row row-cols-1 row-cols-md-3">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
  {% endfor %}

{% else %}

<!-- Display projects without categories -->

{% assign sorted_projects = site.projects | sort: "importance" %}

  <!-- Generate cards for each project -->

{% if page.horizontal %}

  <div class="container">
    <div class="row row-cols-1 row-cols-md-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="row row-cols-1 row-cols-md-3">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
{% endif %}
</div>
