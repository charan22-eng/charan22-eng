<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/hyderabad.webp">
    <img src="./assets/hyderabad.svg" width="100%" alt="Sri Charan Resmai — Backend systems and applied AI. A coding desk overlooking Charminar at sunset.">
  </picture>
</p>

# Sri Charan Resmai

I build backend systems and applied AI tools. My projects explore how to recover logs after a parser bug, turn field reports into schedule updates, and catch merge conflicts before a code review.

I study Information Technology at **VNR VJIET, Hyderabad** and I’m looking for **software engineering and forward-deployed engineering internships**.

[Email me](mailto:resmaisricharan1@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sri-charan-rao/) · [All repositories](https://github.com/charan22-eng?tab=repositories)

## Selected projects

### [Replayable Log Pipeline](https://github.com/charan22-eng/replayable-log-pipeline) · Rust, Kafka, OpenSearch

When a parser misreads a field, analysts need a way to correct past results. This pipeline preserves the original bytes so they can compare two parser versions on the same events and publish a corrected dataset.

In a **15-minute benchmark**, the pipeline accepted **1,730,929 events**. The archive and OpenSearch both matched that count.

[Watch the demo (1m 55s)](https://github.com/charan22-eng/replayable-log-pipeline/releases/download/v0.2.0/demo.mp4) · [Read the benchmark and recovery tests](https://github.com/charan22-eng/replayable-log-pipeline/blob/main/docs/validation.md) · [View the console](https://github.com/charan22-eng/replayable-log-pipeline/blob/main/docs/images/console.png)

<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/replay-static.svg">
    <img src="./assets/replay.svg" width="100%" alt="Rust collectors capture events. The pipeline archives the original bytes, replays them through two parser versions and compares the results.">
  </picture>
</p>

### [SiteSync](https://github.com/charan22-eng/SiteSync) · Python, SQLite, Primavera P6

Field supervisors describe progress in diaries and spreadsheets. Planners need dates against specific activities. SiteSync applies clear updates to a local schedule, routes ambiguous reports to a planner and keeps each decision linked to its source.

[Walk through a sample project](https://github.com/charan22-eng/SiteSync#demonstrate-the-field-to-schedule-workflow) · [Explore the P6 integration tests](https://github.com/charan22-eng/SiteSync/blob/main/tests/test_p6_pilot.py)

### [Respro](https://github.com/charan22-eng/Respro) · Node.js, Git, PostgreSQL

Two pull requests can touch the same file and still merge cleanly. Respro runs a trial Git merge so reviewers can distinguish file overlap from a reproducible conflict and coordinate follow-up tasks.

[Get Respro](https://respro-download.vercel.app/) · [Read the verification steps](https://github.com/charan22-eng/Respro#verification)

## More projects

| Project | Technical focus |
| --- | --- |
| [Peer/Link](https://github.com/charan22-eng/Peer-to-Peer-Encrypted-File-Transfer) | Browser file transfers over WebRTC with AES-GCM chunk encryption, a relay fallback and a final hash check. |
| [API monitoring](https://github.com/charan22-eng/Api-Failure-Prediction-System) | A Spring Boot poller streams response times through Kafka to a Python service that flags unusual latency with Isolation Forest. |
| [TalentScope](https://github.com/charan22-eng/TalentScope-Multi-Model-Edition) | Compares seven models and highlights uncertainty and disagreement for human review. |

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
