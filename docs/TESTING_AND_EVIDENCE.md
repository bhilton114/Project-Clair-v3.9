# Testing and Evidence

**Historical V3.9 record.** The milestones and open items below refer to this repository’s research stage. For the current technical overview and trial results, see the [Project Clair research hub](https://github.com/bhilton114/Clair#metrics).

Project Clair uses deterministic regression testing to check architectural contracts and prevent previously repaired failures from silently returning.

## V3.9 regression snapshot

The current authoritative full-Smoke baseline is the last fully closed workstream, CLCOG-001A4:

| Surface | Result |
|---|---:|
| Full Smoke suite | 2,635 passed |
| Optional environment-dependent skip | 1 skipped |
| Warnings | 64 |
| Failures | 0 |
| Errors | 0 |
| CLCOG-001A4 | Closed / passed |
| CLCOG-001A5 | Active; final live closure pending |
| Combined F4/F5 safety contracts | 47 passed |
| F5B safe-fetch contracts | 18 passed |
| F5C4 DNS-pinning contracts | 5 passed |
| Legacy search/fetch regression | 1 passed |

The earlier F5 closure baseline was 2,617 passed. It remains preserved in the sanitized F5 checkpoint as historical evidence.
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
