<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/hyderabad.webp">
    <img src="./assets/hyderabad.svg" width="100%" alt="Sri Charan Resmai — Backend systems and applied AI. A coding desk overlooking Charminar at sunset.">
  </picture>
</p>

# Sri Charan Resmai

I build backend systems and applied AI tools. I’m interested in how teams recover from mistakes, whether that means replaying logs after a parser bug or tracing a schedule update to the original field report.

I study Information Technology at **VNR VJIET, Hyderabad** and am seeking **software development (SDE) and forward-deployed engineering (FDE) internships**.

[Portfolio](https://charan22-eng.github.io/charan22-eng/) · [Résumé (PDF)](https://charan22-eng.github.io/charan22-eng/Sri-Charan-Resmai.pdf) · [Email](mailto:resmaisricharan1@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sri-charan-rao/) · [Project directory](https://github.com/charan22-eng/charan22-eng/blob/main/PROJECTS.md)

## Engineering results

| Project | What I measured |
| --- | --- |
| [Replayable Log Pipeline](https://github.com/charan22-eng/replayable-log-pipeline/blob/main/docs/benchmark-audit.md) | Archive and search counts matched **1,730,929 admissions** after a 15-minute run. Precompiling templates cut median encoding time by **31.1%** in a [separate benchmark](https://github.com/charan22-eng/replayable-log-pipeline#diagnosing-generator-pressure). |
| [SiteSync](https://github.com/charan22-eng/SiteSync/blob/main/samples/evaluation_results.json) | On **120 synthetic reports**, the matcher recovered 72 of 77 known links with no wrong recommendations. It flagged all 43 cases requiring review. |
| [Respro](https://github.com/charan22-eng/Respro/blob/main/docs/merge-benchmark.md) | Trial merges matched Git on **130 replays** across Flask and Click, identifying 18 conflicts. A shared-file rule raised 16 false alarms. |
| [Permission-aware RAG](https://github.com/charan22-eng/Permission-Aware-Multi-Tenant-RAG/blob/main/eval/ranking.json) | MiniLM retrieved the reference in the top five for **58 of 60** answerable questions. A second tenant received zero passages across 70 checks. |
| [API Latency Monitor](https://github.com/charan22-eng/Api-Failure-Prediction-System/blob/main/ml-service/evaluation.json) | On **1,200 synthetic readings**, a slowdown threshold reduced false alerts from 64 to 4. Precision reached 98.67% while recall fell to 68.52%. |
| [Peer/Link](https://github.com/charan22-eng/Peer-to-Peer-Encrypted-File-Transfer/blob/main/client/e2e/transfer.spec.ts) | **Five loopback tests** passed in [Chromium and Firefox](https://github.com/charan22-eng/Peer-to-Peer-Encrypted-File-Transfer/actions/runs/50679494392), covering downloaded bytes, ZIP contents, resume, corrupt data and storage failure. |

## Project walkthroughs

### [Replayable Log Pipeline](https://github.com/charan22-eng/replayable-log-pipeline) · Rust, Kafka, OpenSearch

When a parser misreads a field, analysts need a way to correct past results. This pipeline preserves the original bytes so they can compare two parser versions on the same events and publish a corrected dataset. I added [Prometheus and Grafana monitoring](https://github.com/charan22-eng/replayable-log-pipeline/blob/main/docs/monitoring.md) to track archive lag, failed jobs and dropped messages.

[Watch the demo (1m 55s)](https://github.com/charan22-eng/replayable-log-pipeline/releases/download/v0.2.0/demo.mp4) · [Read the benchmark and recovery tests](https://github.com/charan22-eng/replayable-log-pipeline/blob/main/docs/validation.md) · [View the console](https://github.com/charan22-eng/replayable-log-pipeline/blob/main/docs/images/console.png)

<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/replay-static.svg">
    <img src="./assets/replay.svg" width="100%" alt="Rust collectors capture events. The pipeline archives the original bytes, replays them through two parser versions and compares the results.">
  </picture>
</p>

### [SiteSync](https://github.com/charan22-eng/SiteSync) · Python, SQLite, Primavera P6

Field supervisors describe progress in diaries and spreadsheets. Planners need dates against specific activities. SiteSync applies clear updates to a local schedule, routes ambiguous reports to a planner and keeps each decision linked to its source. For Hindi and mixed-language notes, supplying an activity ID improved matching from 8/12 to 12/12 in paired tests.

[Try the demo](https://sitesync-field-to-p6.speckledeagle16.chatgpt.site/workspace) · [Compare manual and assisted review](https://github.com/charan22-eng/SiteSync/blob/main/docs/P6_PILOT.md#compare-manual-and-assisted-review-with-a-planner) · [Walk through a sample project](https://github.com/charan22-eng/SiteSync#demonstrate-the-field-to-schedule-workflow) · [Explore the P6 integration tests](https://github.com/charan22-eng/SiteSync/blob/main/tests/test_p6_pilot.py)

### [Respro](https://github.com/charan22-eng/Respro) · Node.js, Git, PostgreSQL

Two pull requests can touch the same file and still merge cleanly. Respro runs a trial Git merge so reviewers can distinguish file overlap from a reproducible conflict and coordinate follow-up tasks.

[Explore 100 recorded merges](https://charan22-eng.github.io/charan22-eng/#replays) · [Get Respro](https://respro-download.vercel.app/) · [Read the verification steps](https://github.com/charan22-eng/Respro#verification)

## Collaboration

In a [merged Kala Vaani pull request](https://github.com/Revanth-432/Kala-Vaani/pull/1), I fixed checkout for carts containing products from multiple sellers, split orders by seller and added inventory checks.

## Background

<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/education-static.svg"><img src="./assets/education.svg" align="center" width="30" height="30" alt=""></picture> &nbsp; **Education** · B.Tech in Information Technology at VNR VJIET · **9.05/10 CGPA**

<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/ranks-static.svg"><img src="./assets/ranks.svg" align="center" width="30" height="30" alt=""></picture> &nbsp; **Exam ranks** · All India Rank **89** in the National Information Technology Exam · State Rank **402** in ECET 2025

<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/coding-static.svg"><img src="./assets/coding.svg" align="center" width="30" height="30" alt=""></picture> &nbsp; **Problem solving** · **300+** data structures and algorithms problems solved

## Tools and training

<p>
  <picture>
    <source media="(max-width: 680px) and (prefers-reduced-motion: reduce)" srcset="./assets/tools-mobile-static.svg">
    <source media="(max-width: 680px)" srcset="./assets/tools-mobile.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/tools-static.svg">
    <img src="./assets/tools.svg" width="100%" alt="Backend — Java, Spring Boot, Python, FastAPI, Rust, Node.js. Data and infrastructure — Kafka, PostgreSQL, MongoDB, OpenSearch, Docker. AI and web — scikit-learn, Sentence Transformers, TypeScript, React, Next.js. Job simulations — AWS Solutions Architecture, Tata Data Analytics and GenAI, Walmart Global Tech Software Engineering, JPMorgan Chase Software Engineering.">
  </picture>
</p>
