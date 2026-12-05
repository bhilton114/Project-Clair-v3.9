# Limitations

**Historical V3.9 record.** The milestones and open items below refer to this repository’s research stage. For the current technical overview and trial results, see the [Project Clair research hub](https://github.com/bhilton114/Clair#metrics).

Project Clair v3.9 is an advanced research prototype. Public documentation should be read with the following limitations in mind.

## Regression tests are not universal proof

A large passing test suite demonstrates implementation consistency within the tested surface. It does not prove that every possible input, attack, environment, or deployment condition is safe.

## Architecture is not equivalent to alignment

Clair explores structural separation between generative capability and authoritative control. This is a narrower and more testable claim than solving general AI alignment.

## External tools remain external dependencies

When optional network services or external tools are used, their availability, data quality, and behavior remain outside Clair's direct control. Clair's architecture attempts to bound how those outputs may influence authoritative state.

## Public documentation is intentionally incomplete

This repository omits replication-enabling implementation details. Therefore it is not intended to serve as a complete independent reproduction specification.

## Environment-dependent capabilities

Some optional capabilities depend on local machine configuration or external software. The current regression snapshot includes one optional environment-dependent OCR skip.

## Human evaluation remains important

Automated tests can detect many structural regressions, but they do not replace careful review of architecture, usability, evidence quality, or real-world behavior.
