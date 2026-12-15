# Research

Preprints by **Ajin Baby** ([ORCID 0009-0007-6190-9516](https://orcid.org/0009-0007-6190-9516)) on AI-enabled cloud
infrastructure, agent reliability, and the Model Context Protocol.

**Read them at [ajinb.github.io/research](https://ajinb.github.io/research/)** or at
[cloudandsre.com/research](https://cloudandsre.com/research/), the canonical home.

| Paper | Date · version | Full text | Companion code |
|---|---|---|---|
| [What the Sandbox Would Have Blocked: Replaying Sandbox Policies over 147,000 Coding-Agent Runs](https://ajinb.github.io/research/sandbox-replay/) | 2026-12 · v1.0 | [PDF](sandbox-replay/sandbox-replay.pdf) | [`trajectory-lab`](https://github.com/ajinb/trajectory-lab) |
| [Reconstructed, Not Stale: A Context-Provenance Study of 958,000 Edits in 147,000 Coding-Agent Trajectories](https://ajinb.github.io/research/reconstructed-not-stale/) | 2026-12 · v1.0 | [PDF](reconstructed-not-stale/reconstructed-not-stale.pdf) | [`trajectory-lab`](https://github.com/ajinb/trajectory-lab) |
| [The Price of Persistence: Cost per Resolved Issue, the Failure Tax, and Value-Optimal Step Caps in 147,000 Coding-Agent Runs](https://ajinb.github.io/research/price-of-persistence/) | 2026-12 · v1.0 | [PDF](price-of-persistence/price-of-persistence.pdf) | [`trajectory-lab`](https://github.com/ajinb/trajectory-lab) |
| [Never Used Again: Reuse Distance, Utilization and Eviction Policies for the Context of 147,000 Coding-Agent Runs](https://ajinb.github.io/research/context-reuse-eviction/) | 2026-12 · v1.0 | [PDF](context-reuse-eviction/context-reuse-eviction.pdf) | [`trajectory-lab`](https://github.com/ajinb/trajectory-lab) |
| [Audit Slices: How Much of a Coding-Agent Trace a Reviewer Must Read, and How Often There Is Nothing to Read](https://ajinb.github.io/research/audit-slices/) | 2026-12 · v1.0 | [PDF](audit-slices/audit-slices.pdf) | [`trajectory-lab`](https://github.com/ajinb/trajectory-lab) |
| [Stateless Protocol, Stateful Problem: Durability, Retry, and Retention Policy for MCP Tasks](https://ajinb.github.io/research/stateless-protocol-stateful-problem/) | 2026-09 · v0.1 | [PDF](stateless-protocol-stateful-problem/stateless-protocol-stateful-problem.pdf) | [`mcp-task-reliability`](https://github.com/ajinb/mcp-task-reliability) |
| [From Incident to Failing Build: Incident-Derived Regression Testing for AI-Agent Guardrails](https://ajinb.github.io/research/incident-derived-regression-testing/) | 2026-09 · v0.1 | [PDF](incident-derived-regression-testing/incident-derived-regression-testing.pdf) | [`agent-incident-corpus`](https://github.com/ajinb/agent-incident-corpus) |
| [Stable by Design: A Control-Theoretic Account of AI-Driven Self-Healing Remediation Loops](https://ajinb.github.io/research/stable-by-design-remediation-loops/) | 2026-09 · v0.3.1 | [PDF](stable-by-design-remediation-loops/stable-by-design-remediation-loops.pdf) | [`remediation-stability-sim`](https://github.com/ajinb/remediation-stability-sim) |
| [Error Budgets for Autonomy: SLO-Driven Authority Management for Autonomous AI Operators](https://ajinb.github.io/research/error-budgets-for-autonomy/) | 2026-09 · v0.3.1 | [PDF](error-budgets-for-autonomy/error-budgets-for-autonomy.pdf) | [`autonomy-budget`](https://github.com/ajinb/autonomy-budget) |

All 9 are **preprints, not peer reviewed**. Every measured result reproduces from the
companion repository, and each repository's test suite pins the published results.

## Cite

```bibtex
@techreport{baby2026sandbox,
  title       = {What the Sandbox Would Have Blocked: Replaying Sandbox Policies over 147,000 Coding-Agent Runs},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/sandbox-replay/}
}

@techreport{baby2026reconstructed,
  title       = {Reconstructed, Not Stale: A Context-Provenance Study of 958,000 Edits in 147,000 Coding-Agent Trajectories},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/reconstructed-not-stale/}
}

@techreport{baby2026price,
  title       = {The Price of Persistence: Cost per Resolved Issue, the Failure Tax, and Value-Optimal Step Caps in 147,000 Coding-Agent Runs},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/price-of-persistence/}
}

@techreport{baby2026context,
  title       = {Never Used Again: Reuse Distance, Utilization and Eviction Policies for the Context of 147,000 Coding-Agent Runs},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/context-reuse-eviction/}
}

@techreport{baby2026audit,
  title       = {Audit Slices: How Much of a Coding-Agent Trace a Reviewer Must Read, and How Often There Is Nothing to Read},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/audit-slices/}
}

@techreport{baby2026stateless,
  title       = {Stateless Protocol, Stateful Problem: Durability, Retry, and Retention Policy for MCP Tasks},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/stateless-protocol-stateful-problem/}
}

@techreport{baby2026incident,
  title       = {From Incident to Failing Build: Incident-Derived Regression Testing for AI-Agent Guardrails},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/incident-derived-regression-testing/}
}

@techreport{baby2026stable,
  title       = {Stable by Design: A Control-Theoretic Account of AI-Driven Self-Healing Remediation Loops},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/stable-by-design-remediation-loops/}
}

@techreport{baby2026error,
  title       = {Error Budgets for Autonomy: SLO-Driven Authority Management for Autonomous AI Operators},
  author      = {Ajin Baby},
  year        = {2026},
  institution = {cloudandsre.com},
  type        = {Preprint},
  url         = {https://cloudandsre.com/research/error-budgets-for-autonomy/}
}
```

The same entries are in [`papers.bib`](papers.bib).

## How this repo works

The papers are written and built in the cloudandsre.com site repository. This repo is a
generated mirror: `scripts/sync.py` copies each PDF byte-for-byte and renders a landing page
per paper with the Highwire Press `citation_*` tags that Google Scholar reads. Edit a paper
at the source, then re-run the sync. Do not edit the files here by hand.

```bash
python3 scripts/sync.py --site ../cloudandsre-site
```

## Rights

© Ajin Baby. The papers are posted for reading and citation. The companion code is
licensed separately in each companion repository.
