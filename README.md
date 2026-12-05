# Project Clair v3.9

**Historical V3.9 record.** The milestones and open items below refer to this repository’s research stage. For the current technical overview and trial results, see the [Project Clair research hub](https://github.com/bhilton114/Clair#metrics).

**Public research and technical documentation for a local-first governed cognitive architecture.**

Project Clair explores a simple but demanding architectural thesis:

> **Generative capability is not authority.**

A model or tool may propose language, interpretations, evidence, plans, or actions. Those proposals do not automatically become trusted memory, verified truth, privileged execution, or authoritative system state.

Clair v3.9 is an independent research prototype focused on separating useful cognitive capability from the mechanisms that control identity, memory, verification, authorization, persistence, and recovery.

## V3.9 checkpoint status

**Version:** 3.9  
**Stage:** Advanced research prototype  
**Public repository type:** Documentation and selected non-enabling evidence  
**Source release:** Not included

Verified V3.9 regression snapshot:

- **2,635 passed**
- **1 optional environment-dependent skip**
- **64 warnings**
- **0 failures**
- **0 errors**

Workstreams at the V3.9 checkpoint:

- **CLCOG-001A4:** Closed / passed
- **CLCOG-001A5:** Active; final live procedural closure remains pending

The earlier F5 closure baseline was **2,617 passed**. The sanitized F5 checkpoint is retained as historical evidence rather than presented as the current overall baseline.

A combined F4/F5 safety regression also completed with **47 passing contracts**.

These results demonstrate implementation consistency and regression coverage. They are **not** presented as proof that Clair solves general AI alignment, eliminates all failure modes, or establishes consciousness, sentience, or AGI.

## What Clair is exploring

Clair is designed around several high-level principles:

- **Local-first operation.** Core cognition, identity, governance, memory, and baseline reasoning are designed to remain functional without internet access.
- **Model-independent authority.** Generative models are treated as optional capability providers rather than owners of identity, truth, permissions, or persistent state.
- **Governed memory.** Information is not treated as durable learning merely because it was generated, observed, or retrieved.
- **Explicit verification.** Evidence quality and epistemic state are represented separately from fluent language generation.
- **Bounded tools.** Tool access is authorized and constrained independently from a model's request to use a tool.
- **Auditable state changes.** Provenance, authorization, persistence, and recovery are treated as system concerns rather than prompt conventions.
- **One authoritative pipeline.** Candidate generation may be flexible, but authoritative state transitions remain governed.

## High-level architecture

```mermaid
flowchart LR
    U[User / Environment] --> I[Perception & Routing]
    I --> M[Governed Memory & Retrieval]
    M --> R[Candidate Reasoning]
    R --> V[Verification]
    V --> G[Governance & Authorization]
    G --> O[Answer / Bounded Action]

    T[Optional Models & Tools] --> R
    A[Audit / Provenance / Recovery] -. constrains .-> M
    A -. constrains .-> G
```

This diagram is intentionally high-level. It communicates trust boundaries and research direction without disclosing proprietary implementation details.

## Evidence snapshot

The current public evidence surface includes selected regression totals, sanitized milestone summaries, and high-level descriptions of the classes of failure being tested.

The latest network/tool-boundary hardening milestone covered:

- bounded retrieval,
- destination authorization,
- connection-time destination pinning,
- redirect reauthorization,
- proxy isolation,
- preservation of HTTPS hostname identity,
- regression compatibility across existing retrieval behavior.

See [Testing and Evidence](docs/TESTING_AND_EVIDENCE.md) and the sanitized [F5 checkpoint](checkpoints/CLPKG-001F5.md).

## What this repository contains

This repository is intended to contain:

- public architecture documentation,
- research framing,
- high-level governance principles,
- sanitized milestone/checkpoint summaries,
- selected non-enabling test evidence,
- limitations and open research questions,
- sanitized UI and proof-of-concept media when available.

## What this repository intentionally does not contain

This repository does **not** publish:

- the proprietary Clair core source code,
- exact governance algorithms,
- policy tables or numeric thresholds,
- replication-enabling state-transition logic,
- detailed recovery internals,
- full adversarial contract implementations,
- security-sensitive implementation details,
- private user data, memory, logs, or credentials.

That boundary is deliberate. Public evidence should demonstrate that the research exists without turning the repository into a reconstruction manual.

## Research framing

A recurring design distinction in Clair is:

> **A system proposing X is different from the system being authorized to treat X as established state.**

That separation applies to memory, truth classification, tool use, privileged actions, and persistent state.

Another useful shorthand is:

> **Candidate parallelism, authority seriality.**

Candidate work may be generated flexibly. Durable authoritative state changes remain controlled.

## Documentation

This repository preserves the V3.9 research snapshot. Visit the [Project Clair hub](https://github.com/bhilton114/Clair) for the full development timeline.

- [Download the non-confidential technical overview (Word)](docs/Project_Clair_Non_Confidential_Technical_Overview.docx)
- [Research manuscripts](research/README.md)
- [Checkpoint index](checkpoints/README.md)

- [Architecture](docs/ARCHITECTURE.md)
- [Governance Principles](docs/GOVERNANCE.md)
- [Threat Model](docs/THREAT_MODEL.md)
- [Testing and Evidence](docs/TESTING_AND_EVIDENCE.md)
- [Limitations](docs/LIMITATIONS.md)
- [Roadmap](docs/ROADMAP.md)
- [Public Disclosure Policy](docs/PUBLIC_DISCLOSURE_POLICY.md)
- [Media Safety Checklist](docs/MEDIA_SAFETY_CHECKLIST.md)

The [publication manifest](PUBLICATION_MANIFEST.json) records the original [V3.9 package snapshot](https://github.com/bhilton114/Project-Clair-v3.9/tree/71abc2946e78eb739d71aa9267a1133e78dc038a). Its hashes describe the files in that revision.

## Security and disclosure

Please do not post exploit details, credentials, private logs, or suspected security-sensitive implementation information in a public Issue. See [SECURITY.md](SECURITY.md).

## Rights

No open-source license is provided for the non-public Project Clair implementation. This repository is a public-facing research/documentation surface and should not be interpreted as a release of the underlying proprietary source code.

See [RIGHTS.md](RIGHTS.md) for the repository's disclosure statement.

---

**Project Clair v3.9**  
Independent research prototype  
Public documentation repository
