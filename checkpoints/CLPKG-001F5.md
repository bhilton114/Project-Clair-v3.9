# CLPKG-001F5 — Network / Tool-Boundary Hardening

**Status:** CLOSED / PASS
**Version:** Clair v3.9
**Date:** 2026-08-03

## Purpose

F5 focused on strengthening the boundary between a requested network capability and the network destination the system is actually authorized to access.

## High-level result

The completed milestone established and regression-tested a bounded retrieval path covering:

- outbound destination authorization,
- bounded response handling,
- connection-time destination pinning,
- redirect reauthorization,
- isolation from ambient proxy substitution,
- preservation of HTTPS hostname identity,
- compatibility with existing search/fetch behavior.

The proprietary implementation and full adversarial test logic are intentionally not published.

## Verification snapshot

| Verification surface | Result |
|---|---:|
| F5B targeted contracts | 18 passed |
| F5C4 targeted contracts | 5 passed |
| Legacy search/fetch regression | 1 passed |
| Combined F4/F5 safety contracts | 47 passed |
| Full Smoke suite | 2,617 passed |
| Optional environment-dependent skip | 1 skipped |
| Warnings | 64 |
| Failures | 0 |
| Errors | 0 |

## Research significance

The milestone extends Clair's broader authority principle down into tool execution:

> A requested target is not automatically an authorized execution target.

The system is designed to preserve a distinction between a capability proposal and the authority to carry that proposal through to external state.

## Limitation

This milestone demonstrates tested implementation behavior for the covered contracts. It does not establish universal network security or prove safety against every possible attack.
