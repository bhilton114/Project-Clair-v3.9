# Architecture Overview

Project Clair v3.9 explores a governed cognitive architecture in which generative capability and authoritative system control are separated.

## Public architecture view

```mermaid
flowchart LR
    U[User / Environment] --> P[Perception & Routing]
    P --> M[Governed Memory & Retrieval]
    M --> C[Candidate Reasoning]
    C --> V[Verification]
    V --> G[Governance & Authorization]
    G --> O[Answer / Bounded Action]

    X[Optional Models & Tools] --> C
    E[Evidence / Provenance] --> V
    A[Audit / Recovery] -. constrains .-> M
    A -. constrains .-> G
```

## Trust-boundary principle

The architectural question is not merely whether a model can produce a useful answer. It is whether the surrounding system is authorized to treat a generated or retrieved artifact as trusted state.

The public architecture therefore distinguishes:

1. **Candidate generation**
   - interpretation,
   - retrieval,
   - summarization,
   - hypothesis generation,
   - plan proposals.

2. **Authoritative state transition**
   - memory admission,
   - verification status,
   - permission enforcement,
   - privileged execution,
   - persistence,
   - recovery.

A model or tool may participate in the first category. It does not automatically own the second.

## Local-first boundary

Clair is designed so that core identity, governance, memory, baseline reasoning, and recovery do not require an internet connection. Networked models and tools are capability extensions rather than required owners of system continuity.

## One authoritative pipeline

Clair's design favors one governed path from input to authoritative outcome. Internal candidate work may be flexible, but persistent state changes should not be resolved by competing uncontrolled authority paths.

## Deliberate abstraction

This document does not disclose exact internal modules, policy algorithms, thresholds, transition tables, security tokens, recovery internals, or other replication-enabling implementation details.
