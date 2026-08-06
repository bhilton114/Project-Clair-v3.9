# Media Safety Checklist

Use this checklist before adding screenshots, terminal captures, diagrams, or proof-of-concept media to the public repository.

## Remove or hide

- usernames and personal names not intended for publication,
- local filesystem paths,
- machine names,
- API keys, tokens, credentials, cookies, or session identifiers,
- private URLs, internal hostnames, ports, or endpoints,
- user memory or conversation content,
- private documents,
- proprietary source code,
- exact policy formulas or thresholds,
- detailed security implementation,
- full adversarial test logic,
- internal recovery or authorization artifacts.

## Prefer showing

- the polished UI,
- a user question,
- a concise evidence/source view,
- the resulting answer,
- a high-level verification or confidence state,
- a refusal or "unknown" result when evidence is insufficient,
- aggregate test results,
- high-level architecture diagrams.

## Image hygiene

- crop unused desktop/browser areas,
- remove EXIF or other metadata before publication,
- avoid screenshots containing unrelated tabs or notifications,
- verify text is readable at normal GitHub width,
- use PNG for UI screenshots,
- use descriptive filenames,
- include concise alt text in Markdown.

## Final test

A public screenshot should demonstrate **behavior**, **evidence**, or **research structure** without exposing the implementation needed to reproduce Clair's proprietary mechanisms.
