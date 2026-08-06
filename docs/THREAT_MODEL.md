# Threat Model

Project Clair's public threat model focuses on failures that can occur when a capable generative component is allowed to influence persistent or privileged state.

## Representative threat classes

- self-authorization,
- hallucination propagation,
- memory poisoning,
- authority escalation,
- tool escalation,
- identity or governance drift,
- cross-user or cross-session leakage,
- provenance loss,
- ambiguous recovery or replay,
- unsafe recursive behavior,
- network destination substitution or rebinding.

## Architectural response

The research direction is to make selected unsafe state transitions structurally unavailable to a generator rather than relying only on the generator to obey instructions.

High-level controls include:

- explicit authorization boundaries,
- evidence qualification,
- bounded memory admission,
- separate verification state,
- constrained tool access,
- auditable persistence,
- recovery integrity checks,
- bounded network retrieval.

## Network/tool-boundary hardening

The completed F5 milestone tested high-level invariants including:

- authorization of outbound destinations,
- connection-time binding to authorized destinations,
- redirect reauthorization,
- isolation from ambient proxy substitution,
- preservation of HTTPS hostname identity,
- compatibility regression checks.

Detailed exploit reproductions and implementation-specific security mechanisms are intentionally excluded from the public repository.

## Limits of the threat model

No finite test suite proves that all possible attacks or failure modes have been eliminated. The published threat model describes areas the implementation is explicitly designed and tested to constrain.
