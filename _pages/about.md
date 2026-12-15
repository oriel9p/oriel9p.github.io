---
permalink: /
title: "👋 Hi There, I'm Oriel"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

![Myoglobin ribbon structure](/images/myoglobin-ribbon.png){: .align-right width="260px"}

🧑‍🔬 I'm a **Research Scientist at [OriginAI](https://www.originai.co)**.

🎓 I hold a PhD in Computer Science from Ben-Gurion University of the Negev, where I was part of the [Big Biomedical Data Lab](https://nadavrap.com) advised by [Nadav Rappoport](https://scholar.google.com/citations?user=zL-QE0cAAAAJ&hl=en).

🔬 I do applied NLP research, specifically **post-training alignment and evaluation of LLMs**, and **multi-agent systems**. I'm currently working on stabilization of LLM alignment via RL (GRPO), and prevention of reward hacking during optimization.

## 📰 News

* **Late 2026** · [MedUPS](https://arxiv.org/abs/2608.01012), our framework for aligning LLMs on mid-stream clinical decisions, was accepted to **AAAI 2027**.
* **Oct 2026** · Our nationwide cohort study on diabetes control and advanced anti-rheumatic treatment in rheumatoid arthritis appeared in [Joint Bone Spine](https://doi.org/10.1016/j.jbspin.2026.106110).
* **Jul 2026** · [ProtSent: Protein Sentence Transformers](https://arxiv.org/abs/2605.06830) was presented at the **ICML 2026 FM4LS workshop** in Seoul.
* **Jul 2025** · [LCHAIM](https://aclanthology.org/2025.findings-acl.413/) accepted to **Findings of ACL 2025**.
* **Feb 2025** · Presented [CUPCase](https://ojs.aaai.org/index.php/AAAI/article/view/35050) at **AAAI 2025** in Philadelphia.

## 📜 Selected Publications

* [MedUPS: Towards Diagnostic Assistance in Uncommon Medical Cases with Large Language Models](https://arxiv.org/abs/2608.01012) · **AAAI 2027**
* [ProtSent: Protein Sentence Transformers](https://arxiv.org/abs/2605.06830) · **ICML 2026 FM4LS Workshop**
* [CUPCase: Clinically Uncommon Patient Cases and Diagnoses Dataset](https://ojs.aaai.org/index.php/AAAI/article/view/35050) · **AAAI 2025**
* [LCHAIM - Investigating Long Context Reasoning in Hebrew](https://aclanthology.org/2025.findings-acl.413/) · **Findings of ACL 2025**

## ✈️ Conferences

* [AAAI 2027](https://aaai.org/conference/aaai/aaai-27/) · Montreal (upcoming)
* [ICML 2026, FM4LS Workshop](https://icml2026fm4ls.github.io/) · Seoul
* [ACL 2025](https://2025.aclweb.org/) · Vienna
* [AAAI 2025](https://aaai.org/conference/aaai/aaai-25/) · Philadelphia
* [ICLR 2024](https://iclr.cc/Conferences/2024) · Vienna
* [AIME 2024](https://aime24.aimedicine.info/) · Salt Lake City

{% include conf-gallery.html %}

## 🧪 Currently Trying to Figure Out

The dynamics of over-optimizing proxy rewards in reinforcement learning based post-training of LLMs. And how to make LLMs reason *forward* through a patient's trajectory, deciding the next test, image or consult under uncertainty, instead of only guessing the final diagnosis.

<div class="fig-row">
  <figure><img src="/images/fig-proxy-accuracy.svg" alt="Accuracy@8 vs training steps: Method 1 and Method 2 shoot up after step 50 and plateau near 0.9, while Ours and Clean reward rise to about 0.65 by step 75 and stay flat"></figure>
  <figure><img src="/images/fig-hack-rate.svg" alt="Hack rate vs training steps: Method 1 and Method 2 climb to nearly 100% by step 50, while Ours and Clean reward stay around 5% throughout"></figure>
</div>
<p style="font-size:.8em;color:#666;margin-top:-.5em">Left: the proxy reward keeps climbing for over-optimized runs, long after real capability stops improving. Right: the same runs, measured by how often the policy exploits the reward instead of solving the task.</p>
<style>.fig-row{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:1em 0}.fig-row figure{margin:0}.fig-row img{width:100%;height:auto}@media (max-width:700px){.fig-row{grid-template-columns:1fr}}</style>

## 🏢 The Lab

Mini-me as CEO, and agent teams that read papers, write code, run experiments and fight Overleaf. Inspired by the ChatDev org chart, drawn in 8-bit.

{% include agent-lab.html %}

## 📘 Teaching Experience

* Intro to Computer Science in Python · C for Mechanical Engineering · Intro to Python · Data Structures in Java

<p style="font-size:.75em;color:#888">Myoglobin ribbon image: public domain, via Wikimedia Commons (based on PDB entry 1MBO).</p>
