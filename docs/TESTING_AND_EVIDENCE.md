# Testing and Evidence

Project Clair uses deterministic regression testing to check architectural contracts and prevent previously repaired failures from silently returning.

## Current verified snapshot

As of the v3.9 F5 closure checkpoint:

| Surface | Result |
|---|---:|
| Full Smoke suite | 2,617 passed |
| Optional environment-dependent skip | 1 skipped |
| Warnings | 64 |
| Failures | 0 |
| Errors | 0 |
| Combined F4/F5 safety contracts | 47 passed |
| F5B safe-fetch contracts | 18 passed |
| F5C4 DNS-pinning contracts | 5 passed |
| Legacy search/fetch regression | 1 passed |

## What these results support

These results support claims about:

- implementation consistency,
- regression coverage,
- preservation of selected trust boundaries,
- deterministic behavior under the tested contracts.

## What these results do not support

They do **not** prove:

- general AI alignment,
- universal robustness,
- elimination of all security failures,
- consciousness or sentience,
- AGI,
- safety in every deployment context.

## Evidence philosophy

Project Clair's public evidence policy is deliberately conservative:

> **Evidence before claims.**

Public statements should distinguish between:

- implemented and tested behavior,
- architectural design intent,
- active research questions,
- future work.

Detailed proprietary test implementations are not included in this public repository.
