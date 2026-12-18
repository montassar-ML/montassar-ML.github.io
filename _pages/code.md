---
layout: page
title: Code
permalink: /code/
description: Open code, workflows and teaching material from my research. Everything here is on GitHub.
nav: true
nav_order: 2
---

<div class="code-intro">
<p>I write the tools I need to run simulations at scale and to check what machine-learning models tell me. The repositories below are grouped by what they are for. Licensed programs (Gaussian, ORCA, AMS) are never redistributed; each repository explains what you need to install yourself.</p>
</div>

<h2 class="code-group">Research code</h2>
<div class="code-grid">

<a class="code-card" href="https://github.com/montassar-ML/cp2k-rs-agentic-mace-active-learning">
  <h3>CP2K-rs for agentic computational catalysis</h3>
  <p>Molecular and periodic DFT with CP2K-rs, driven from Python, combined with pretrained MACE potentials and model-disagreement active learning. Test systems: H<sub>2</sub> and H adsorption on Pt(111).</p>
  <span class="code-tags">Python · CP2K · MACE · active learning</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/COSMORS_IL_4617">
  <h3>COSMO-RS screening of 4,617 ionic liquids</h3>
  <p>Activity and Henry coefficients of H<sub>2</sub> and H<sub>2</sub>O in 4,617 ionic liquids (81 cations × 57 anions), with Pareto ranking, PCA and clustering of the chemical space.</p>
  <span class="code-tags">COSMO-RS · Python · data analysis</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/Hybrid-Experimental-Machine-Learning-Framework-for-Optimizing-Graphene-Modified-Membranes">
  <h3>Machine learning for graphene-modified membranes</h3>
  <p>Models, analysis scripts and an interactive predictor for ultrafiltration membranes treating industrial wastewater, trained on experimental data.</p>
  <span class="code-tags">Python · scikit-learn · membranes</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/HACKATHON-MateriaI-nformaticsls">
  <h3>Formation energies of perovskite oxides</h3>
  <p>Composition-based descriptors with linear regression and XGBoost for perovskite formation energy; test MAE 0.117 eV/atom for XGBoost against 0.262 for the linear baseline.</p>
  <span class="code-tags">Python · XGBoost · materials informatics</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/CaMEL-RAG">
  <h3>CaMEL-RAG</h3>
  <p>A retrieval-augmented generation framework (FAISS and Sentence-Transformers) built by our team at the 2025 LLM Hackathon for Applications in Materials Science and Chemistry.</p>
  <span class="code-tags">Python · LLM · RAG</span>
</a>

</div>

<h2 class="code-group">Workflow tools</h2>
<div class="code-grid">

<a class="code-card" href="https://github.com/montassar-ML/orca-workflow-automation">
  <h3>ORCA workflow automation</h3>
  <p>Input generation, local and HPC execution, queue submission, job monitoring and data extraction for ORCA 6.</p>
  <span class="code-tags">Python · Bash · ORCA · HPC</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/gaussian-job-automation">
  <h3>Gaussian 16 job automation</h3>
  <p>A command-line workflow that prepares inputs and scheduler scripts with consistent memory, cores, charge and multiplicity, then submits and tracks jobs.</p>
  <span class="code-tags">Python · Bash · Gaussian 16</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/gaussian-descriptor-toolkit">
  <h3>Gaussian descriptor toolkit</h3>
  <p>Audits finished optimisations and frequency jobs (flags imaginary modes) and extracts energies, orbitals, dipoles and conceptual-DFT descriptors into one CSV.</p>
  <span class="code-tags">Python · Gaussian 16 · descriptors</span>
</a>

</div>

<h2 class="code-group">Guides and courses</h2>
<div class="code-grid">

<a class="code-card" href="https://github.com/montassar-ML/periodic-dft-catalysis-guide">
  <h3>Periodic DFT for catalysis</h3>
  <p>A lecture-style guide from Bloch's theorem and plane waves to building slab models and computing adsorption energies.</p>
  <span class="code-tags">Guide · periodic DFT</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/cp2k-step-by-step">
  <h3>CP2K step by step</h3>
  <p>Read the lesson, inspect the input, run a copy, check the evidence: from a small molecule to convergence studies and HPC runs.</p>
  <span class="code-tags">Tutorial · CP2K</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/molecular-simulation-theory-and-practice">
  <h3>Molecular simulation: theory and practice</h3>
  <p>A graduate-level course connecting statistical mechanics, algorithms, computing resources and interpretation of simulations.</p>
  <span class="code-tags">Course · MD · Monte Carlo</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/dft-for-corrosion-tutorial">
  <h3>DFT for corrosion science</h3>
  <p>Molecular and periodic DFT for corrosion, with a bounded Fe(110)/imidazole case study that states what DFT can and cannot establish.</p>
  <span class="code-tags">Tutorial · surfaces · adsorption</span>
</a>

<a class="code-card" href="https://github.com/montassar-ML/gaussian16-troubleshooting-guide">
  <h3>Gaussian 16 troubleshooting guide</h3>
  <p>A searchable reference for failed Gaussian jobs: input syntax, charge and multiplicity, SCF convergence and optimisation failures.</p>
  <span class="code-tags">Reference · Gaussian 16</span>
</a>

</div>

<p class="code-more">All repositories: <a href="https://github.com/montassar-ML?tab=repositories">github.com/montassar-ML</a></p>
