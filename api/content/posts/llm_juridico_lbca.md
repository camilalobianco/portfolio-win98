---
title: Legal LLM automation
date: 2024-03-01
published: true
category: project
group: work
path: llm_juridico_lbca
cover: /img/icons/notepad_file-0.png
company: Lee, Brock, Camargo Advogados
role: Senior Data Scientist
period: Mar 2024 – Jan 2025 · remote
summary: An LLM automation that reads a legal petition and registers the case, built solo from scratch.
highlights:
  - {value: "80%+", label: "less time to register a new case"}
  - {value: "50%+", label: "lower cost per registration, with no third-party vendors"}
stack: [Python, Amazon Bedrock, AWS, LLMs, BI]
---

## The problem

Every new case at the firm has to be registered from its initial petition by filling in a questionnaire with the case details. That work was manual and depended on third-party vendors. The firm wanted to see how far LLMs could go on it, and on predicting the outcome of rulings.

## What I built

- **An LLM automation on Amazon Bedrock** that reads the initial petition and fills in the questionnaire. I worked alone and end to end: I chose the approach, designed the architecture and shipped it.
- **The backend that runs the models**, including deployment.
- **A litigation decision-support model** that estimates the chance of winning given the judge's history, and the best moment to propose a settlement.
- **BI dashboards** on each client's cases.
