# Governance Principles

Project Clair treats governance as an architectural responsibility rather than a prompt-level expectation.

## Generative capability is not authority

The central rule is:

> **Model output is a candidate artifact, not an authoritative state transition.**

A fluent answer, retrieved passage, proposed action, or generated memory does not become trusted merely because it exists.

## Public-facing epistemic categories

At a high level, Clair reasons about information using explicit epistemic distinctions such as:

- verified,
- provisional,
- ambiguous,
- conflicted,
- rejected,
- unknown.

These public terms describe the research concept. They should not be interpreted as a complete disclosure of internal state schemas or transition rules.

## Memory is governed

A useful public summary is:

> **Memory is not learning until permission, provenance, truth, conflict, revision, and promotion requirements are satisfied.**

The exact admission and promotion mechanisms are intentionally not published here.

## Tool use is governed

A tool request and tool authorization are separate events.

The surrounding system is responsible for deciding whether a requested capability is allowed, what resource boundary applies, and whether returned information is sufficient for an answer or state change.

## Recovery is governed

Project Clair treats recovery as more than restarting a process:

> **Recovery restores governed continuity, not merely process availability.**

Persistent state should not automatically resume authority after interruption without integrity and scope checks.

## Candidate parallelism, authority seriality

Candidate generation can be flexible or concurrent. Durable authoritative commits should remain governed and serializable.
