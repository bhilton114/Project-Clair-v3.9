# Security Policy

Project Clair's public repository intentionally excludes security-sensitive implementation details and proprietary source code.

## Reporting a security concern

Do **not** publish exploit details, credentials, private logs, access tokens, private endpoints, or reconstruction-enabling security information in a public Issue.

If GitHub private vulnerability reporting is enabled for this repository, use that channel. Otherwise, contact the repository maintainer privately through the maintainer's GitHub profile before disclosing technical details.

A useful report should include:

- the affected public artifact or documented behavior,
- the observed security concern,
- the minimum reproduction detail necessary to understand the issue,
- whether the issue appears to expose private information or implementation details.

## Scope

Public documentation may describe classes of mitigations or trust boundaries at a high level. The repository intentionally does not expose the full security implementation.

Security claims in this repository should be read as claims about tested implementation behavior within the stated evaluation scope, not guarantees against every possible failure mode.
